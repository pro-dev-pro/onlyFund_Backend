import binascii
import hmac
from flask import jsonify, make_response
from flask_jwt_extended import create_access_token, create_refresh_token
from dotenv import load_dotenv
import os
import sys

from sqlalchemy import or_
from helpers.connectionDB import ConnectionDB
from model.Permissions.permissions import Permissions
from model.Rols.rols import Rols
from model.Rols.userRols import UserRols
from model.Brokers.mtBroker import MtBroker
from entities.Login.loginModel import LoginModel

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()
from model.Users.users import Users
from dotenv import load_dotenv


class LocalAuth:
    def __init__(self):
        self,
        self.secret_key = os.getenv("JWT_SECRET_KEY")
        self.aud = os.getenv("API_IDENTIFIER")
        self.expiration = os.getenv("EXP_API")
        self.cn = ConnectionDB()

    def jwtLogin(self, login: LoginModel):
        session = self.cn.getSession()
        try:
            user = (
                session.query(Users)
                .filter(
                    or_(Users.username == login.username, Users.mail == login.username)
                )
                .first()
            )
            if user is None:
                message = jsonify(
                    {"result": "UNAUTHORIZED - Wrong username or password"}
                )
                result = make_response(message, 401)
                return result
            if user.isActive == False:
                message = jsonify(
                    {"result": "DISABLE - username was no longer avaible"}
                )
                result = make_response(message, 403)
                return result

            result = session.query(UserRols).filter_by(userId=user.id).first()
            rol = session.query(Rols).filter_by(id=result.rolId).first()
            permisionList = session.query(Permissions).filter_by(rolId=rol.id).all()
            brokerId = session.query(MtBroker).filter_by(isDefault=True).first()

            permisionListClaims = []
            for permision in permisionList:
                permisionListClaims.append(permision.permision_name)

            digested = hmac.new(
                self.secret_key.encode("utf-8"),
                login.password.encode("utf-8"),
                digestmod="sha256",
            ).digest()
            #digest_hex = binascii.hexlify(digested).decode("utf-8")
            tampered = binascii.unhexlify(user.password)
            if not user or not user.check_password(digested, tampered):
                message = jsonify(
                    {"result": "UNAUTHORIZED - Wrong  username or password"}
                )
                result = make_response(message, 401)
                return result

            userinfo = {
                "name": user.given_name + " " + user.family_name,
                "email": user.mail,
                "picture": user.picture,
                "description": user.description1,
                "username": user.username,
                "user_id": user.id,
                "email_verified": user.email_verified,
                "kyc_verified": user.kyc_verified,
                "coupon_permission": user.coupon_permision,
                "referral_permision": user.referral_permision,
                "rol": rol.rol_name,
                "trustDevice": int(login.trustDevice),
                "brokerId": brokerId.id,
                "active": user.isActive,
            }

            additional_claims = {
                "aud": self.aud,
                "permissions": permisionListClaims,
                "userinfo": userinfo,
            }

            access_token = create_access_token(
                identity=user,
                additional_claims=additional_claims,
                fresh=True,
            )
            refresh_token = create_refresh_token(
                identity=user,
                additional_claims=additional_claims,
            )
            return jsonify(access_token=access_token, refresh_token=refresh_token)
        except Exception as e:
            session.rollback()
            print(f"Error creating rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)
