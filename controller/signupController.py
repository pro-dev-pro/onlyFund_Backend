# signupController.py
import binascii
import hmac
import json

from flask import make_response, request
from flask_restful import Resource
from sqlalchemy import func
from entities.Notifications.NotificationPubSub import NotificationPubSub
from model.Affiliates.affiliates import Affiliates
from model.Users.users import Users
from handlers.Encrypt import EncryptUtil
from repositories.Affiliates.AffiliatesRepository import AffiliateRepository
from repositories.Rols.RolsRepository import RolsRepository
from repositories.Users.UsersRepository import UsersRepository

from services.passwordGen.passwordService import PasswordService

from dotenv import load_dotenv
import os
import sys

from services.redis.pubSubService import PubSubService

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class SignupController(Resource):

    def post(self):

        data = request.get_json()
        userRepository = UsersRepository()
        encrypt = EncryptUtil()
        passwordGen = PasswordService(16)
        password_dash = passwordGen.password_gen_http()
        user = Users(**data)
        user.password = password_dash
        if data["username_referral_link"] == "":
            user.username_referral_link = None
            user.referral_permision = False
        else:
            user.username_referral_link = data["username_referral_link"]
            user.referral_permision = True
        user.createdBy = "system"
        secret_key = os.getenv("JWT_SECRET_KEY")
        digested = hmac.new(
            secret_key.encode("utf-8"),
            user.password.encode("utf-8"),
            digestmod="sha256",
        ).digest()
        digest_hex = binascii.hexlify(digested).decode("utf-8")
        user.password = digest_hex
        isUserCreated = userRepository.createUser(user)

        if isUserCreated == True:
            # Get the user database id to set rol relationship
            getUser = userRepository.getUserbyUserName(user.username)

            # Assign rol to  the user

            # db service call to create database
            db_rol_service = RolsRepository()
            rolId = db_rol_service.getRolbyName("client")

            # Create rol in database
            isRolCreated = db_rol_service.createUserRol(getUser.id, rolId.id)

            if isRolCreated == True:
                # create affiliate if exist
                if user.username_referral_link is not None:
                    affiliates = Affiliates()
                    referred = userRepository.getUserbyUserName(user.username_referral_link)
                    affiliates.commissionType = "NA"
                    affiliates.customLevel = False
                    affiliates.customTier = False
                    affiliates.earnedComission = 0
                    affiliates.totalCost = 0
                    affiliates.userId = getUser.id
                    affiliates.userReferedId = referred.id
                    affiliates.createdBy = "system"
                    affiliates.updatedBy = "system"
                    affiliates.createdAt = func.now()
                    affiliates.updatedAt = func.now()
                    affiliateRepository = AffiliateRepository()
                    affiliateRepository.createAffiliate(affiliates)

                replaceable = [user.username, password_dash,getUser.given_name, getUser.family_name]
                notificationPubSub = NotificationPubSub()
                notificationPubSub.obj = {"mail": user.mail, "obj": replaceable}
                notificationPubSub.subject = "welcomedash"
                notificationPubSub.type = "smtp"

                notification = json.dumps(notificationPubSub.__json__())
                pubSubService = PubSubService()
                pubSubService.publishChannel("app:notifications", notification)

                result = make_response("User Created", 201)
                return result
