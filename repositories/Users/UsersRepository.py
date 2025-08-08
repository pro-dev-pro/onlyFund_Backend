from flask import json
from helpers import connectionDB
from model.Affiliates.UniLevel import UniLevel
from model.Affiliates.MultiLevel import MultiLevel
from model.Affiliates.Tier import Tier
from model.Affiliates.UserUniLevel import UserUniLevel
from model.Affiliates.UserMultiLevel import UserMultiLevel
from model.Affiliates.UserTier import UserTier
from model.Rols.rols import Rols
from model.Rols.userRols import UserRols
from entities.Users.signupModel import SignupModel
from entities.Users.signupResponseModel import SignupResponseModel
from entities.Users.userModel import UserModel
from entities.Users.userRolModel import UserRolModel
from repositories.Users.IUsersRepository import IUsersRepository
from model.Users.users import Users
from dotenv import load_dotenv
from sqlalchemy import create_engine, exists, func, update
from sqlalchemy.orm import sessionmaker
import os
import sys

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


def user_list_json(obj):
    return {
        "id": obj.id,
        "username": obj.username,
        "given_name": obj.given_name,
        "family_name": obj.family_name,
        "picture": obj.picture,
        "mail": obj.mail,
        "phone": obj.phone,
        "bio": obj.bio,
        "minWithdrawal": obj.minWithdrawal,
        "customPercentage": obj.customPercentage,
        "couponPercentage": obj.couponPercentage,
        "maxCouponAllowed": obj.maxCouponAllowed,
        "totalComissionEarned": obj.totalComissionEarned,
        "totalEarned": obj.totalEarned,
        "totalOrders": obj.totalOrders,
        "totalAmount":str(obj.totalAmount),
        "totalEarned":str(obj.totalEarned),
        "pendingpayment":str(obj.pendingpayment),
        "paidLastMonth":str(obj.paidLastMonth),
        "totalComissionEarned":str(obj.totalComissionEarned),
        "monthlyAmount":str(obj.monthlyAmount),
        "monthlyOrders":str(obj.monthlyOrders),
        "email_code": obj.email_code,
        "email_verified": obj.email_verified,
        "kyc_verified": obj.kyc_verified,
        "coupon_permision": obj.coupon_permision,
        "referral_permision": obj.referral_permision,
        "asMfa": obj.asMfa,
        "asAgrements": obj.asAgrements,
        "asNewsletter": obj.asNewsletter,
        "description1": obj.description1,
        "description2": obj.description2,
        "username_referral_link": obj.username_referral_link,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "last_withdrawal": obj.updatedAt.strftime("%Y-%m-%d"),
        "last_login": obj.last_login,
        "last_ip": obj.last_ip,
        "logins_count": obj.logins_count,
        "isActive": obj.isActive,
    }


class UsersRepository(IUsersRepository):

    def __init__(self):
        self.cn = connectionDB.ConnectionDB()

    def signupUser(self, user: SignupResponseModel, user_req: SignupModel):
        session = self.cn.getSession()
        try:
            obj = Users(
                username=user.username,
                given_name=user.given_name,
                family_name=user.family_name,
                mail=user.email,
                email_verified=False,
                phone="",
                asMfa=False,
                asAgrements=user_req.terms,
                asNewsletter=user_req.newsletter,
                username_referral_link=user_req.referred,
                description1="",
                description2="",
                picture="",
                createdBy=user_req.createdBy,
                updatedBy=user_req.createdBy,
                last_ip="",
                logins_count=0,
                isActive=True,
            )
            session.add(obj)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error signing up user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def createUser(self, user: UserModel):
        session = self.cn.getSession()
        try:
            obj = Users(
                username=user.username,
                given_name=user.given_name,
                family_name=user.family_name,
                bio=user.bio,
                wallet=user.wallet,
                mail=user.mail,
                kyc_verified=user.kyc_verified,
                coupon_permision=user.coupon_permision,
                referral_permision=user.referral_permision,
                username_referral_link=user.username_referral_link,
                email_verified=user.email_verified,
                phone=user.phone,
                asMfa=user.asMfa,
                asAgrements=False,
                asNewsletter=False,
                password=user.password,
                description1=user.description1,
                description2=user.description2,
                picture=user.picture,
                createdBy=user.createdBy,
                updatedBy=user.createdBy,
                last_ip="",
                logins_count=0,
                isActive=True,
            )
            session.add(obj)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating user: {e}")
            return False
        finally:
            self.cn.closeSession(session)


    def updateUserPassword(self, user: Users):
        session = self.cn.getSession()
        try:
            obj = session.query(Users).filter_by(id=user.id).first()
            obj.password = user.password
            obj.createdBy = user.createdBy
            obj.updatedBy = user.createdBy

            obj.isActive = True
            session.commit()
            return user
        except Exception as e:
            session.rollback()
            print(f"Error updating order: {e}")
            return None
        finally:
            self.cn.closeSession(session)

    def updateUser(self, user: Users):
        session = self.cn.getSession()
        try:
            obj = session.query(Users).filter_by(id=user.id).first()
            obj.bio = user.bio
            obj.description1 = user.description1
            obj.description2 = user.description2

            obj.totalOrders = user.totalOrders 
            obj.totalAmount = user.totalAmount 
            obj.totalEarned = user.totalEarned 
            obj.pendingpayment = user.pendingpayment
            obj.paidLastMonth = user.paidLastMonth
            obj.totalComissionEarned= user.totalComissionEarned
            obj.monthlyAmount = user.monthlyAmount 
            obj.monthlyOrders = user.monthlyOrders 

            obj.picture = user.picture
            obj.wallet = user.wallet
            obj.customPercentage = user.customPercentage
            obj.couponPercentage = user.couponPercentage
            obj.maxCouponAllowed = user.maxCouponAllowed
            obj.createdBy = user.createdBy
            obj.updatedBy = user.createdBy

            obj.isActive = True
            session.commit()
            return user
        except Exception as e:
            session.rollback()
            print(f"Error updating user: {e}")
            return None
        finally:
            self.cn.closeSession(session)

    def deleteUsers(self, id: str):
        session = self.cn.getSession()
        try:
            obj = session.query(Users).filter_by(id=id).first()
            session.delete(obj)
            session.commit()
            return True
        except Exception as e:
            print(f"Error deleting user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUserbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Users).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUserbyIdVal(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Users).filter_by(id=id).first()
            session.close()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUserbyUserName(self, username: str):
        session = self.cn.getSession()
        try:
            result = session.query(Users).filter_by(username=username).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUserbyMail(self, mail: str):
        session = self.cn.getSession()
        try:
            result = session.query(Users).filter_by(mail=mail).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getAdminStat(self):
        session = self.cn.getSession()
        try:
            result = (
                session.query(
                    func.count(Users.id).label("registered"),
                    func.sum(Users.totalComissionEarned).label("total_comission"),
                )
                .filter(Users.isActive == True)
                .one()
            )
            return result
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    def CheckUserbyUserName(self, username: str):
        session = self.cn.getSession()
        try:
            result = session.query(Users).filter_by(username=username).count()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def CheckReferalbyUserName(self, username: str):
        session = self.cn.getSession()
        try:
            result = (
                session.query(Users).filter_by(username=username, isActive=True).count()
            )
            return result
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def CheckUserbyEmail(self, email: str):
        session = self.cn.getSession()
        try:
            result = session.query(Users).filter_by(mail=email).count()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    def getUsers(self):
        session = self.cn.getSession()
        try:
            list = session.query(Users).all()
            json_array_string = json.dumps([user_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUsersWithRol(self):

        session = self.cn.getSession()
        try:
            list = session.query(Users).all()
            userRolList = []
            for obj in list:
                userRolModel = UserRolModel()

                result = session.query(UserRols).filter_by(userId=obj.id).first()
                if result is None:
                    continue
                rol = session.query(Rols).filter_by(id=result.rolId).first()
                
                userRolModel.rol = rol.rol_name
                userRolModel.id = obj.id
                userRolModel.username = obj.username
                userRolModel.given_name = obj.given_name
                userRolModel.family_name = obj.family_name
                userRolModel.picture = obj.picture
                userRolModel.mail = obj.mail
                userRolModel.phone = obj.phone
                userRolModel.bio = obj.bio
                userRolModel.wallet = obj.wallet
                userRolModel.minWithdrawal = obj.minWithdrawal
                userRolModel.customPercentage = obj.customPercentage
                userRolModel.couponPercentage = obj.couponPercentage
                userRolModel.maxCouponAllowed = obj.maxCouponAllowed
                userRolModel.totalComissionEarned = obj.totalComissionEarned
                userRolModel.totalEarned = obj.totalEarned
                userRolModel.totalOrders = obj.totalOrders
                userRolModel.email_verified = obj.email_verified
                userRolModel.kyc_verified = obj.kyc_verified
                userRolModel.coupon_permision = obj.coupon_permision
                userRolModel.referral_permision = obj.referral_permision
                userRolModel.asMfa = obj.asMfa
                userRolModel.asAgrements = obj.asAgrements
                userRolModel.asNewsletter = obj.asNewsletter
                userRolModel.description1 = obj.description1
                userRolModel.description2 = obj.description2
                userRolModel.username_referral_link = obj.username_referral_link
                userRolModel.createdBy = obj.createdBy
                userRolModel.updatedBy = obj.updatedBy
                userRolModel.createdAt = obj.createdAt
                userRolModel.updatedAt = obj.updatedAt
                userRolModel.last_login = obj.last_login
                userRolModel.last_ip = obj.last_ip
                userRolModel.logins_count = obj.logins_count
                userRolModel.isActive = obj.isActive
                userRolList.append(userRolModel.__json___())

            json_array_string = json.dumps(userRolList)
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def UpdateCouponPermision(self, username: str, flag: bool):
        session = self.cn.getSession()
        try:
            result = session.query(Users).filter_by(username=username).first()
            result.coupon_permision = flag
            session.commit()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error updating coupon permission: {e}")
            return None
        finally:
            self.cn.closeSessin(session)

    def UpdateUserEnable(self, username: str, flag: bool):
        session = self.cn.getSession()
        try:
            result = session.query(Users).filter_by(username=username).first()
            result.isActive = flag
            session.commit()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error updating user enable: {e}")
            return None
        finally:
            self.cn.closeSession(session)

    def UpdateReferralPermision(self, username: str, flag: bool):
        session = self.cn.getSession()
        try:
            result = session.query(Users).filter_by(username=username).first()
            result.referral_permision = flag
            session.commit()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error updating referral permission: {e}")
            return None
        finally:
            self.cn.closeSession(session)

    def getSupportUsers(self):
        session = self.cn.getSession()
        colaboratorList = []  # type: ignore
        try:
            rols = (
                session.query(Rols)
                .filter(Rols.rol_name.in_(["admin", "support"]))
                .all()
            )
            for rol in rols:
                userRols = session.query(UserRols).filter_by(rolId=rol.id).all()
                for user in userRols:
                    bookuser = session.query(Users).filter_by(id=user.userId).first()
                    rol = session.query(Rols).filter_by(id=user.rolId).first()
                    colab = {
                        "username": bookuser.username,
                        "picture": bookuser.picture,
                        "id": bookuser.id,
                        "rol": rol.rol_name,
                    }
                    colaboratorList.append(colab)
            return colaboratorList
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def approveKycUsers(self, id: str, userName: str):
        session = self.cn.getConnection()
        try:
            query = update(Users).where(Users.id == id)
            query = query.values(kyc_verified=True)
            query = query.values(updatedBy=userName)
            session.execute(query)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error approving KYV for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def rejectKycUsers(self, id: str, userName: str):
        session = self.cn.getSession()
        try:
            query = update(Users).where(Users.id == id)
            query = query.values(kyc_verified=False)
            query = query.values(updatedBy=userName)
            session.execute(query)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error rejecting KYC for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def resetEarned(self, id: str):
        session = self.cn.getSession()
        try:
            query = update(Users).where(Users.id == id)
            query = query.values(totalEarned=0)
            session.execute(query)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getValidateComission(self, id: str):
        session = self.cn.getSession()
        try:
            uni_result = (
                session.query(UserUniLevel).filter(UserUniLevel.userId == id).count()
            )

            multi_result = (
                session.query(UserMultiLevel)
                .filter(UserMultiLevel.userId == id)
                .count()
            )

            tier_result = session.query(UserTier).filter(UserTier.userId == id).count()

            return {
                "uni_result": uni_result,
                "multi_result": multi_result,
                "tier_result": tier_result,
            }
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getValidateUserType(self, id: str):
        session = self.cn.getSession()
        try:
            uni_result = (
                session.query(UniLevel)
                .join(UserUniLevel)
                .filter(UniLevel.id == UserUniLevel.id)
                .filter(UserUniLevel.userId == id)
                .first()
            )
            if uni_result == None:
                uni_result = ""
            else:
                uni_result = uni_result.id

            multi_result = (
                session.query(MultiLevel)
                .join(UserMultiLevel)
                .filter(MultiLevel.id == UserMultiLevel.id)
                .filter(UserMultiLevel.userId == id)
                .first()
            )
            if multi_result == None:
                multi_result = ""
            else:
                multi_result = multi_result.id

            tier_result = (
                session.query(Tier)
                .join(UserTier)
                .filter(Tier.id == UserTier.id)
                .filter(UserTier.userId == id)
                .first()
            )
            if tier_result == None:
                tier_result = ""
            else:
                tier_result = tier_result.id

            return {
                "uni_result": uni_result,
                "multi_result": multi_result,
                "tier_result": tier_result,
            }
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def resetComission(self, id: str):

        session = self.cn.getSession()
        try:
            query = update(Users).where(Users.id == id)
            query = query.values(totalComissionEarned=0)
            session.execute(query)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def getPayDays(self, id: str):
        session = self.cn.getSession()
        try:
            uni_result = (
                session.query(UserUniLevel).filter(UserUniLevel.userId == id).count()
            )

            if uni_result>0:
                unilevelId= session.query(UserUniLevel).filter(UserUniLevel.userId == id).first().unilevelId
                return session.query(UniLevel).filter(UniLevel.id == unilevelId).first().withdrawalDay
            multi_result = (
                session.query(UserMultiLevel)
                .filter(UserMultiLevel.userId == id)
                .count()
            )
            if multi_result>0:
                multiLevelId = session.query(UserMultiLevel).filter(UserMultiLevel.userId == id).first().multiLevelId
                return session.query(MultiLevel).filter(MultiLevel.id == multiLevelId).first().withdrawalDay
            
            tier_result = session.query(UserTier).filter(UserTier.userId == id).count()

            if tier_result>0:
                tierId = session.query(UserTier).filter(UserTier.userId == id).first().tierId
                return session.query(Tier).filter(Tier.id == tierId).first().withdrawalDay

        except Exception as e:
            session.rollback()
            print(f"Error resetting earned amount for user: {e}")
            return False
        finally:
            self.cn.closeSession(session)
