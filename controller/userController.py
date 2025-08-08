import binascii
import hmac
from flask import json, make_response, request, jsonify
from flask_restful import Resource
from sqlalchemy import func
from entities.Notifications.NotificationPubSub import NotificationPubSub
from model.Smtps.smtpConfig import SmtpConfig
from handlers.Encrypt import EncryptUtil
from model.Rols.rols import Rols
from repositories.Affiliates.AffiliatesRepository import AffiliateRepository
from repositories.Brokers.BrokerRepository import BrokerRepository
from repositories.MtAccounts.MtAccountRepository import MtAccountRepository
from repositories.Orders.OrdersRepository import OrdersRepository
from repositories.Rols.RolsRepository import RolsRepository
from repositories.Smtps.SmtpRepository import SmtpRepository
from repositories.Users.UsersRepository import UsersRepository
from repositories.Withdrawals.WithdrawalsRepository import WithdrawalsRepository
from services.auth.adminService import AdminService
from services.auth.emailVerificationService import EmailVerificationService
from services.auth.resetPasswordService import ResetPasswordService
from services.auth.rolService import RolService
from services.auth.signupService import SigupService
from entities.Users.userModel import UserModel
from model.Users.users import Users
from services.passwordGen.passwordService import PasswordService
from services.redis.pubSubService import PubSubService
from services.smtp.smtpService import SmtpService
from dotenv import load_dotenv
from helpers.randomCode import randomCode
import os
import sys


sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()
from dotenv import load_dotenv


class UserController(Resource):

    # @requires_auth
    def get(self):
        userRepository = UsersRepository()
        username = request.args.get("username")
        mail = request.args.get("mail")
        id = request.args.get("id")
        referal = request.args.get("referal")
        rol = request.args.get("rol")
        stat = request.args.get("stat")
        support = request.args.get("support")
        checkUser = request.args.get("checkUser")
        checkMail = request.args.get("checkMail")
        mtaccs = request.args.get("mtaccs")
        val = request.args.get("val")
        tier = request.args.get("tier")
        count = request.args.get("count")
        paydays = request.args.get("paydays")

        if paydays is not None and id is not None:
            return userRepository.getPayDays(id)
        if tier is not None and id is not None and count is not None:
            result = userRepository.getValidateComission(id)
            json_obj_string = json.dumps(result)
            return jsonify(json.loads(json_obj_string))
        if tier is not None and id is not None and val is not None:
            result = userRepository.getValidateUserType(id)
            json_obj_string = json.dumps(result)
            return jsonify(json.loads(json_obj_string))
        if username is not None and mtaccs is not None:
            user = userRepository.getUserbyUserName(username=username)
            mtAccountRepository = MtAccountRepository()
            result = mtAccountRepository.getMtAccountsbyUserId(user.id)
            return jsonify(result)

        if checkUser is not None:
            count = userRepository.CheckUserbyUserName(username)
            if count != 0:
                return True
            else:
                return False
        if checkMail is not None:
            count = userRepository.CheckUserbyEmail(mail)
            if count != 0:
                return True
            else:
                return False
        if support is not None:
            return jsonify(userRepository.getSupportUsers())
        if stat is not None:
            result = userRepository.getAdminStat()
            return jsonify(
                {
                    "registered": result.registered,
                    "total_comission": result.total_comission,
                }
            )
        if username is not None and referal == "true":
            result = userRepository.CheckReferalbyUserName(username)
            existReferal = False
            if result > 0:
                existReferal = True
            return existReferal
        if username is not None:
            result = userRepository.getUserbyUserName(username)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is not None and val is not None:
            result = userRepository.getUserbyId(id)
            if result == None:
                return jsonify({})
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is not None:
            result = userRepository.getUserbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif rol is not None:
            return userRepository.getUsersWithRol()
        elif username is None and id is None:
            return jsonify(userRepository.getUsers())

    def post(self):
        userRepository = UsersRepository()
        recovery = request.args.get("recovery")
        email = request.args.get("email")

        if recovery is not None:
            passwordGen = PasswordService(16)
            password_dash = passwordGen.password_gen_http()

            user = userRepository.getUserbyMail(email)
            user.password = password_dash
            secret_key = os.getenv("JWT_SECRET_KEY")
            digested = hmac.new(
                secret_key.encode("utf-8"),
                user.password.encode("utf-8"),
                digestmod="sha256",
            ).digest()
            digest_hex = binascii.hexlify(digested).decode("utf-8")
            user.password = digest_hex
            userRepository.updateUserPassword(user)
            replaceable = [user.given_name, user.username, password_dash]
            notificationPubSub = NotificationPubSub()
            notificationPubSub.obj = {"mail": email, "obj": replaceable}
            notificationPubSub.subject = "reset"
            notificationPubSub.type = "smtp"

            notification = json.dumps(notificationPubSub.__json__())
            pubSubService = PubSubService()
            pubSubService.publishChannel("app:notifications", notification)
            result = make_response("Password Requested", 200)
            return result

        data = request.get_json()
        userRepository = UsersRepository()
        encrypt = EncryptUtil()
        passwordGen = PasswordService(16)
        password_dash = passwordGen.password_gen_http()
        user = Users()
        user.given_name = data["given_name"]
        user.family_name = data["family_name"]
        user.username = data["username"]
        user.mail = data["mail"]
        user.description1 = data["description1"]
        user.description2 = data["description2"]
        user.referral_permision = data["referral_permision"]
        user.coupon_permision = data["coupon_permision"]
        user.password = password_dash
        user.createdBy = data["createdBy"]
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
            # Create rol in database
            isRolCreated = db_rol_service.createUserRol(getUser.id, data["rolId"])

            if isRolCreated == True:
                # Send account email verification
                smtpRepository = SmtpRepository()

                smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()
                smtpService = SmtpService(
                    "System Credentials",
                    data["mail"],
                    None,
                    smtpConfig.server,
                    smtpConfig.login,
                    encrypt.decode_base64(smtpConfig.password),
                    smtpConfig.port,
                )
                replaceable = [
                    user.username,
                    password_dash,
                    user.given_name,
                    user.family_name,
                ]
                body = smtpService.buildBody("welcomedash", replaceable)
                smtpService.send_mail(body)

                result = make_response("User Created", 201)
                return result

    def put(self):
        userRepository = UsersRepository()
        rolRepository = RolsRepository()
        username = request.args.get("username")
        referral = request.args.get("referral")
        coupon = request.args.get("coupon")
        active = request.args.get("active")
        profile = request.args.get("profile")
        recovery = request.args.get("recovery")

        if username is not None and referral is not None:
            userRepository = UsersRepository()
            referralFlag: bool = False
            if referral == "true":
                referralFlag = True
            if referral == "false":
                referralFlag = False
            userRepository.UpdateReferralPermision(username, referralFlag)
            return jsonify({"message": "Users updated"})
        if username is not None and coupon is not None:
            userRepository = UsersRepository()
            couponFlag: bool = False
            if coupon == "true":
                couponFlag = True
            if coupon == "false":
                couponFlag = False
            userRepository.UpdateCouponPermision(username, couponFlag)
            return jsonify({"message": "Users updated"})
        if username is not None and active is not None:
            userRepository = UsersRepository()
            activeFlag: bool = False
            if active == "true":
                activeFlag = True
            if active == "false":
                activeFlag = False
            userRepository.UpdateUserEnable(username, activeFlag)
            return jsonify({"message": "Users updated"})
        if username is None:

            data = request.get_json()
            users = Users()
            users.id = data["id"]
            users.customPercentage = data["customPercentage"]
            users.couponPercentage = data["couponPercentage"]
            users.maxCouponAllowed = data["maxCouponAllowed"]
            users.bio = data["bio"]
            users.description1 = data["description1"]
            users.description2 = data["description2"]
            users.phone = data["phone"]
            users.picture = data["picture"]
            users.wallet = data["wallet"]
            users.updatedBy = data["updatedBy"]

            if profile is None:
                rolUpdate = rolRepository.updateUserRol(users.id, data["rolId"])
                if rolUpdate == True:
                    users.isActive = True
                    users.updatedAt = func.now()
                    userRepository.updateUser(users)

            users.updatedAt = func.now()
            userRepository.updateUser(users)

            return jsonify({"result": True})

    def delete(self):
        userRepository = UsersRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = userRepository.deleteUsers(id)
            return jsonify({"message": "Users updated with id {}".format(result["id"])})


class UserRequestController(Resource):

    def get(self):
        userId = request.args.get("userId")
        username = request.args.get("username")
        userdashstat = request.args.get("userdashstat")
        useraffiliatestat = request.args.get("useraffiliatestat")
        useraffiliatepurchase = request.args.get("useraffiliatepurchase")
        myaffiliatestats = request.args.get("myaffiliatestats")
        myaffiliatelist = request.args.get("myaffiliatelist")
        fromdate = request.args.get("fromdate")
        todate = request.args.get("todate")

        if fromdate == "undefined" or todate == "undefined":
            return jsonify("[]")

        if fromdate is not None and todate is not None and myaffiliatelist is not None:
            affiliateRepository = AffiliateRepository()
            result = affiliateRepository.getMyAffiliatesFiltered(
                username, fromdate, todate
            )
            return jsonify(result)

        if username is not None and myaffiliatestats is not None:
            affiliateRepository = AffiliateRepository()
            result = affiliateRepository.getMyAffiliateStat(username)
            json_obj_string = json.dumps(result)
            return jsonify(json.loads(json_obj_string))

        if username is not None and myaffiliatelist is not None:
            affiliateRepository = AffiliateRepository()
            result = affiliateRepository.getMyAffiliates(username)

            json_obj_string = json.dumps(result)
            return jsonify(json.loads(json_obj_string))

        if userdashstat is not None and username is not None:

            mtAccountRepository = MtAccountRepository()
            withdrawalsRepository = WithdrawalsRepository()

            funded = mtAccountRepository.getFundedAccountsByUser(username)
            withdrawal = withdrawalsRepository.getWithdrawalUserStat(username)
            withdrawal["funded"] = funded
            json_obj_string = json.dumps(withdrawal)
            return jsonify(json.loads(json_obj_string))

        if useraffiliatestat is not None and username is not None:
            affiliateRepository = AffiliateRepository()
            affiliateStat = affiliateRepository.getUserAffiliateStat(username)
            json_obj_string = json.dumps(affiliateStat)
            return jsonify(json.loads(json_obj_string))

        if useraffiliatepurchase is not None and username is not None:
            ordersRepository = OrdersRepository()
            purchaseList = ordersRepository.getOrderUserStat(username)
            json_obj_string = json.dumps(purchaseList)
            return jsonify(json.loads(json_obj_string))

        mtAccountRepository = MtAccountRepository()
        return mtAccountRepository.getMtAccountbyUserId(userId, True)

    def post(self):
        email = request.args.get("email")
        resend = request.args.get("resend")
        userId = request.args.get("id")

        if email is not None and resend is None:
            resetPasswordService = ResetPasswordService(email)
            result = resetPasswordService.reset_password_http()
            return True
        if resend is not None and email is not None:
            mtAccountRepository = MtAccountRepository()
            brokerRepository = BrokerRepository()
            broker = brokerRepository.getBrokerDefault()
            result = mtAccountRepository.getMtAccountbyUserId(userId, False)
            smtpRepository = SmtpRepository()
            smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()
            encrypt = EncryptUtil()
            account_template = "<p><strong>Login:</strong>{{login}}</p> <p><strong>Password:</strong>{{password}}</p><br/>"
            credentials = ""

            for mtAccount in result:
                credentials += account_template.replace(
                    "{{login}}", mtAccount.login
                ).replace("{{password}}", encrypt.decode_base64(mtAccount.password))

            smtpService = SmtpService(
                "Resend Credentials from system",
                email,
                None,
                smtpConfig.server,
                smtpConfig.login,
                encrypt.decode_base64(smtpConfig.password),
                smtpConfig.port,
            )
            replaceable = [broker.server, credentials]
            body = smtpService.buildBody("resend", replaceable)
            return smtpService.send_mail(body)

    # def put(self):
