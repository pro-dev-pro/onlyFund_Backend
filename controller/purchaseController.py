# PurchaseController.py
import binascii
import datetime
from decimal import Decimal
import hmac
import json
import uuid
import pdfkit
from flask import app, make_response, request, jsonify
from flask_restful import Resource
from sqlalchemy import func
from entities.CrypyoChill.CryptoPurchaseRequest import CryptoPurchaseRequest

from entities.CrypyoChill.TransaccionedRequest import Transsacioned
from entities.MtAccounts.LoginInfo import LoginInfo
from entities.NMI.Payment import FiatPayment, Payment
from entities.NMI.PaymentResponse import PaymentResponse
from entities.Notifications.NotificationPubSub import NotificationPubSub
from entities.CrypyoChill.TransaccionedRequest import Passthrough
from model.Coupon.giveaway import Giveaway
from model.Users.users import Users
from model.MtAccounts.mtAccounts import MtAccounts
from model.Orders.orders import Orders
from model.Smtps.smtpConfig import SmtpConfig
from entities.MtAccounts.MtUserModel import MtUserModel
from handlers.Encrypt import EncryptUtil
from model.Orders.ordersUser import OrdersUser
from repositories.Brokers.BrokerRepository import BrokerRepository
from repositories.CertificateTemplate.ChallengeCerficateRepository import (
    ChallengeCerficateRepository,
)
from repositories.Coupon.CouponRepository import CouponRepository
from repositories.Coupon.GiveAwayRepository import GiveawayRepository
from repositories.MtAccounts.MtAccountRepository import MtAccountRepository
from repositories.Orders.OrdersRepository import OrdersRepository
from repositories.PaymentMethod.PaymentMethodRepository import PaymentMethodRepository
from repositories.PriceRates.PriceRatesRepository import PriceRatesRepository
from repositories.Rols.RolsRepository import RolsRepository
from repositories.Smtps.SmtpRepository import SmtpRepository
from repositories.Users.UsersRepository import UsersRepository
from repositories.Memberships.MembershipsRepository import MembershipsRepository
from repositories.Memberships.PhasesRepository import PhasesRepository

from services.affiliatelogic.levels import Levels
from services.metatrader.metatraderapiService import MetatraderApiService
from services.nmi.ccservice import Ccservice
from services.passwordGen.passwordService import PasswordService
from services.qrcode.generator import QrGenerator
from services.redis.pubSubService import PubSubService
from services.smtp.smtpService import SmtpService
from services.paymentHub.payments import Payments
from dotenv import load_dotenv
import os
import sys
from redis import Redis
import socket

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class PurchaseController(Resource):

    def get(self):
        crypto = request.args.get("crypto")
        id = request.args.get("id")
        invoice = request.args.get("invoice")
        coins = request.args.get("coins")
        qr = request.args.get("qr")

        if crypto is not None:
            if coins is not None:
                payment = Payments()
                result = payment.getCoins()
                return jsonify(result)
            if invoice is not None and qr is not None and id is not None:
                qrGenerator = QrGenerator()
                payment = Payments()
                result = json.loads(payment.getInvoice(id))
                img = qrGenerator.getQrCodeFile(result["address"])
                response = make_response(img)
                response.headers["Content-Type"] = "image/png"
                response.headers["Content-Disposition"] = (
                    "inline; filename=%s.png" % "doc_front.png"
                )
                return response
            if id is not None and invoice is not None:
                payment = Payments()
                result = payment.getInvoice(id)
                return jsonify(json.loads(result))

    def post(self):

        crypto = request.args.get("crypto")
        fiat = request.args.get("fiat")
        manual = request.args.get("manual")
        paymentMethod = request.args.get("paymentMethod")
        mtAccount = request.args.get("mtAccount")
        trx = request.args.get("trx")

        redis_client = Redis(
            host=os.getenv("REDIS_SERVER"),
            port=os.getenv("REDIS_PORT"),
            username=os.getenv("REDIS_USER"),
            password=os.getenv("REDIS_PASSWORD"),
            decode_responses=True,
        )
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)

        if crypto == "true":
            order = Orders()
            affiliateCode = ""
            data = request.get_json()
            cryptoPurchaseRequest = CryptoPurchaseRequest(**data)
            ordersRepository = OrdersRepository()
            paymentId = uuid.uuid4()

            order.trasactionId = ordersRepository.getLastOrderId()
            order.orderStatus = "pending"
            order.orderType = "purchase"
            order.paymentStatus = "pending"
            order.items = cryptoPurchaseRequest.passthrough["item"]
            order.details = "Challenge"

            order.paymentId = str(paymentId)
            order.paymentMethod = "crypto"
            order.termsAccept = True
            try:
                order.affiliateCode = cryptoPurchaseRequest.passthrough["affiliateCode"]
                order.couponCode = cryptoPurchaseRequest.passthrough["couponCode"]
                affiliateCode = order.affiliateCode
            except (RuntimeError, KeyError):
                order.affiliateCode = ""
                order.couponCode = ""

            order.total = cryptoPurchaseRequest.passthrough["total"]
            order.tax = cryptoPurchaseRequest.passthrough["tax"]
            order.discount = cryptoPurchaseRequest.passthrough["discount"]
            order.unitPrice = cryptoPurchaseRequest.passthrough["unitPrice"]
            if cryptoPurchaseRequest.passthrough["userId"] != None:
                order.userId = cryptoPurchaseRequest.passthrough["userId"]
            else:
                order.userId = None

            if (
                cryptoPurchaseRequest.passthrough["couponCode"] != None
                or cryptoPurchaseRequest.passthrough["couponCode"] != ""
            ):
                order.asCoupon = True
            else:
                order.asCoupon = False

            if cryptoPurchaseRequest.passthrough["affiliateCode"] != None:
                order.affiliateCode = cryptoPurchaseRequest.passthrough["affiliateCode"]
                order.asAffiliate = True
            else:
                order.affiliateCode = None
                order.asAffiliate = False

            if cryptoPurchaseRequest.passthrough["addons"] != None:
                order.asAddons = True
            else:
                order.asAddons = False

            order.createdBy = "system"
            order.updatedBy = "system"
            order.isActive = True
            order.createdAt = func.now()
            order.updatedAt = func.now()
            ordersRepository.createOrder(order)

            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "email",
                str(cryptoPurchaseRequest.passthrough["email"]),
            )
            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "first_name",
                str(cryptoPurchaseRequest.passthrough["first_name"]),
            )
            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "last_name",
                str(cryptoPurchaseRequest.passthrough["last_name"]),
            )

            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "membershipId",
                str(cryptoPurchaseRequest.passthrough["membershipId"]),
            )

            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "priceRateId",
                str(cryptoPurchaseRequest.passthrough["priceRateId"]),
            )
            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "tax",
                str(cryptoPurchaseRequest.passthrough["tax"]),
            )
            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "total",
                str(cryptoPurchaseRequest.passthrough["total"]),
            )

            cryptoPurchaseRequest.notes = str(paymentId)
            payment = Payments()

            data["notes"] = str(paymentId)
            result = payment.make_payment(data)

            return jsonify(json.loads(result))

        if fiat == "true" and manual is not None:
            order = Orders()
            data = request.get_json()
            fiatPayment = FiatPayment(**data)
            ordersRepository = OrdersRepository()
            userRepository = UsersRepository()
            challengeCerficateRepository = ChallengeCerficateRepository()
            membershipsRepository = MembershipsRepository()
            paymentId = uuid.uuid4()

            order: Orders = Orders()
            
            order.orderStatus = "pending"
            order.orderType = "purchase"
            order.paymentStatus = "pending"
            order.items = fiatPayment.passthrough["item"]
            order.details = fiatPayment.passthrough["item"]
            try:
                if fiatPayment.passthrough["couponCode"] == "":
                    order.couponCode = None
                    order.asCoupon = False
                else:
                    order.couponCode = fiatPayment.passthrough["couponCode"]
                    order.asCoupon = True
            except KeyError:
                order.couponCode = None
                order.couponCode = False
            order.paymentId = str(paymentId)
            order.trasactionId = trx
            order.paymentMethod = paymentMethod
            order.termsAccept = True
            try:
                if fiatPayment.passthrough["affiliateCode"] == "":
                    order.affiliateCode = None
                    order.asAffiliate = False
                else:
                    order.affiliateCode = fiatPayment.passthrough["affiliateCode"]
                    order.asAffiliate = True
            except KeyError:
                order.affiliateCode = None
                order.asAffiliate = False
            order.total = fiatPayment.passthrough["total"]
            order.tax = fiatPayment.passthrough["tax"]
            order.discount = fiatPayment.passthrough["discount"]
            order.unitPrice = fiatPayment.passthrough["unitPrice"]
            order.userId = None

            if fiatPayment.passthrough["addons"] != None:
                order.asAddons = True
            else:
                order.asAddons = False

            order.createdBy = "system"
            order.updatedBy = "system"
            order.isActive = True
            order.createdAt = func.now()
            order.updatedAt = func.now()

            order.paymentStatus = "paid"
            
            order.orderStatus = "completed"
            ordersRepository.createOrder(order)

            passwordGen = PasswordService(16)
            password_dash = passwordGen.password_gen_http()
            dash_password = password_dash
            user = Users()

            email = fiatPayment.passthrough["email"]
            validate_email = userRepository.CheckUserbyEmail(email)
            if validate_email == 0:

                user.given_name = fiatPayment.passthrough["first_name"]
                user.family_name = fiatPayment.passthrough["last_name"]
                user.mail = fiatPayment.passthrough["email"]
                user.username = (
                    str(user.given_name[0]).lower() + str(user.family_name).lower()
                )
                user.password = dash_password
                user.createdBy = "system"
                user.totalAmount = 0
                user.totalComissionEarned = 0
                user.totalEarned = 0
                user.totalOrders = 0
                user.monthlyAmount = 0
                user.monthlyOrders = 0
                user.paidLastMonth = 0
                user.pendingpayment = 0
                secret_key = os.getenv("JWT_SECRET_KEY")
                digested = hmac.new(
                    secret_key.encode("utf-8"),
                    user.password.encode("utf-8"),
                    digestmod="sha256",
                ).digest()

                digest_hex = binascii.hexlify(digested).decode("utf-8")
                user.password = digest_hex
                passwordGen = PasswordService(8)
                password_dash = passwordGen.password_gen_http()
                email_code = password_dash
                user.email_code = email_code
                user.totalAmount = 0
                user.totalComissionEarned = 0
                user.totalEarned = 0
                user.totalOrders = 0
                user.monthlyAmount = 0
                user.monthlyOrders = 0
                user.paidLastMonth = 0
                user.pendingpayment = 0

                userRepository.createUser(user)

                getUser = userRepository.getUserbyMail(email)
                db_rol_service = RolsRepository()
                rolId = db_rol_service.getRolbyName("client")
                # Create rol in database
                db_rol_service.createUserRol(getUser.id, rolId.id)

            getUser = userRepository.getUserbyMail(email)
            priceRateRepository = PriceRatesRepository()
            phasesRepository = PhasesRepository()

            membership = membershipsRepository.getMembershipbyType(
                fiatPayment.passthrough["membershipId"]
            )

            phases = phasesRepository.getFirstPhasebyMembershipId(
                membership.id
            )
            priceRate = priceRateRepository.getPriceRatebyId(
                fiatPayment.passthrough["priceRateId"]
            )

            today = datetime.date.today()
            formatted_date = today.strftime("%Y-%m-%d")
            order = ordersRepository.getOrderPaymentId(str(paymentId))
            order.userId = getUser.id
            

            replaceable = [
                os.getenv("CIA"),
                str(order.trasactionId),
                formatted_date,
                getUser.given_name + " " + getUser.family_name,
                getUser.mail,
                fiatPayment.passthrough["item"],
                str(order.unitPrice),
                str(order.tax),
                str(order.total),
                str(order.total),
            ]
            body = challengeCerficateRepository.getChallengeCerficatebyName(
                "invoice"
            ).template
            body = body.replace("{{cia}}", replaceable[0])
            body = body.replace("{{orderid}}", replaceable[1])
            body = body.replace("{{date}}", replaceable[2])
            body = body.replace("{{clientname}}", replaceable[3])
            body = body.replace("{{clientemail}}", replaceable[4])
            body = body.replace("{{item}}", replaceable[5])
            body = body.replace("{{ammount}}", replaceable[6])
            body = body.replace("{{tax}}", replaceable[7])
            body = body.replace("{{sub}}", replaceable[8])
            body = body.replace("{{total}}", replaceable[9])
            options = {
                "orientation": "portrait",
                "page-size": "A4",
                "margin-top": "10mm",
                "margin-right": "10mm",
                "margin-bottom": "10mm",
                "margin-left": "10mm",
            }
            wkhtml_path = pdfkit.configuration(
                wkhtmltopdf="C:/Program Files/wkhtmltopdf/bin/wkhtmltopdf.exe"
            )
            # configuration=wkhtml_path,
            pdf = pdfkit.from_string(
                configuration=wkhtml_path,
                input=body,
                options=options,
            )
            order.invoiceFile = pdf
            order.asInvoice = True
            order.paymentStatus = "paid"
            order.orderStatus = "completed"
            ordersRepository.updateOrder(order)

            ordersUser = OrdersUser()
            metatraderApiService = MetatraderApiService()
            passwordGen = PasswordService(8)
            password = passwordGen.password_gen_http()
            pas = str(password)
            phases.group = str(phases.group)
            mtUserModel = MtUserModel(
                str(pas),
                str(pas),
                phases.group,
                str(
                    fiatPayment.passthrough["item"]
                    + "-"
                    + getUser.given_name
                    + " "
                    + getUser.family_name
                ),
                str(getUser.mail),
                fiatPayment.passthrough["item"],
                int(phases.available_Leverage),
                str(getUser.given_name),
                str(getUser.family_name),
                None,
            )
            brokerRepository = BrokerRepository()
            brokerId = brokerRepository.getBrokerDefault().id
            if mtAccount == True:
                mtuserAdd = metatraderApiService.userAdd(mtUserModel, str(brokerId))

                if mtuserAdd["login"] != 0:
                    metatraderApiService.addBalance(
                        mtuserAdd["login"],
                        float(priceRate.account_size),
                        str(brokerId),
                    )
                    metatraderApiService.enableAccount(
                        mtuserAdd["login"],
                        False,
                        False,
                        False,
                        True,
                        str(brokerId),
                    )
                    redis_client.rpush("logins", mtuserAdd["login"])
                    mtAccountRepository = MtAccountRepository()
                    mtAccounts = MtAccounts()
                    mtAccounts.group = phases.group
                    mtAccounts.initial_balance = float(priceRate.account_size)
                    mtAccounts.isLive = False
                    mtAccounts.levarage = int(phases.available_Leverage)
                    mtAccounts.login = mtuserAdd["login"]
                    mtAccounts.password = str(pas)
                    mtAccounts.userId = getUser.id
                    mtAccounts.createdBy = getUser.username
                    mtAccounts.updatedBy = getUser.username
                    mtAccounts.membershipId = fiatPayment.passthrough["membershipId"]
                    mtAccountRepository.createMtAccount(mtAccounts)
                    replaceable = [
                        getUser.username,
                        dash_password,
                        broker.server,
                        str(mtuserAdd["login"]),
                        str(mtuserAdd["password"]),
                    ]
                    notificationPubSub = NotificationPubSub()
                    notificationPubSub.obj = {
                        "mail": getUser.mail,
                        "obj": replaceable,
                    }
                    notificationPubSub.subject = "welcome"
                    notificationPubSub.type = "smtp"

                    notification = json.dumps(notificationPubSub.__json__())
                    pubSubService = PubSubService()
                    pubSubService.publishChannel("app:notifications", notification)

                loginInfo = LoginInfo()
                loginInfo.Phase_Id = phases.id
                loginInfo.Challenge_id = membership.id
                loginInfo.Initial_date = datetime.datetime.now().strftime("%Y-%m-%d")
                loginInfo.Account_size = priceRate.account_size
                loginInfo.Balance_top = priceRate.account_size
                loginInfo.Balance_buttom = priceRate.account_size
                loginInfo.Equity = priceRate.account_size
                loginInfo.Profit_target = phases.profit_target
                loginInfo.Daily_draw_down = phases.daily_max_loss
                loginInfo.Overall_draw_down = phases.overal_max_loss
                loginInfo.Profit_target_perc = 0
                loginInfo.Daily_draw_down_perc = 0
                loginInfo.Overall_draw_down_perc = 0
                loginInfo.GrossProfit = 0

                for key, value in loginInfo.__dict__.items():
                    redis_client.hsetnx(mtuserAdd["login"], key, str(value))

            ordersUser.orderId = order.id
            ordersUser.userId = order.userId
            ordersUser.balance = priceRate.account_size
            ordersUser.currentPhase = 1
            if mtAccount == True:
                ordersUser.login = mtuserAdd["login"]
            else:
                ordersUser.login = ""
            ordersUser.asTradingNew = True
            ordersUser.asTradingWeekend = True
            ordersUser.trades = 0
            ordersUser.membershipsId = membership.id
            ordersUser.accountSize = float(priceRate.account_size)
            ordersRepository.createUserOrder(ordersUser)

            brokerRepository = BrokerRepository()
            broker = brokerRepository.getBrokerDefault()

            if order.affiliateCode != None:
                levels = Levels()
                levels.buildCommissionSystem(order.affiliateCode, order.total)

            message = jsonify({"result": format(f"order created")})
            result = make_response(message, 201)
            return result

        if fiat == "true":
            order = Orders()
            data = request.get_json()
            fiatPayment = FiatPayment(**data)
            ordersRepository = OrdersRepository()
            userRepository = UsersRepository()
            challengeCerficateRepository = ChallengeCerficateRepository()
            membershipsRepository = MembershipsRepository()
            paymentId = uuid.uuid4()

            order: Orders = Orders()
            order.trasactionId = ordersRepository.getLastOrderId()
            order.orderStatus = "pending"
            order.orderType = "purchase"
            order.paymentStatus = "pending"
            order.items = fiatPayment.passthrough["item"]
            order.details = "Challenge"
            try:
                order.couponCode = fiatPayment.passthrough["couponCode"]
                order.couponCode = True
            except KeyError:
                order.couponCode = None
                order.couponCode = False
            order.paymentId = str(paymentId)
            order.paymentMethod = "fiat"
            order.termsAccept = True
            try:
                order.affiliateCode = fiatPayment.passthrough["affiliateCode"]
                order.affiliateCode = True
            except KeyError:
                order.affiliateCode = None
                order.asAffiliate = False
            order.total = fiatPayment.passthrough["total"]
            order.tax = fiatPayment.passthrough["tax"]
            order.discount = fiatPayment.passthrough["discount"]
            order.unitPrice = fiatPayment.passthrough["unitPrice"]
            order.userId = None

            if fiatPayment.passthrough["addons"] != None:
                order.asAddons = True
            else:
                order.asAddons = False

            order.createdBy = "system"
            order.updatedBy = "system"
            order.isActive = True
            order.createdAt = func.now()
            order.updatedAt = func.now()

            paymentMethodRepository = PaymentMethodRepository()
            fiat = paymentMethodRepository.getPaymentMethodDefaultFiat()

            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "email",
                str(fiatPayment.passthrough["email"]),
            )
            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "first_name",
                str(fiatPayment.passthrough["first_name"]),
            )
            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "last_name",
                str(fiatPayment.passthrough["last_name"]),
            )

            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "membershipId",
                str(fiatPayment.passthrough["membershipId"]),
            )

            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "priceRateId",
                str(fiatPayment.passthrough["priceRateId"]),
            )
            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "tax",
                str(fiatPayment.passthrough["tax"]),
            )
            redis_client.hsetnx(
                "tmp:purchase:user:" + str(paymentId),
                "total",
                str(fiatPayment.passthrough["total"]),
            )

            redis_client.hsetnx(
                "tmp:purchase:trx:" + str(paymentId),
                "cnumber",
                str(fiatPayment.payment["cnumber"]),
            )
            redis_client.hsetnx(
                "tmp:purchase:trx:" + str(paymentId),
                "expiryMonth",
                str(
                    fiatPayment.payment["expiryMonth"]
                    + fiatPayment.payment["expiryYear"]
                ),
            )
            redis_client.hsetnx(
                "tmp:purchase:trx:" + str(paymentId),
                "cvc",
                str(fiatPayment.payment["cvc"]),
            )
            redis_client.hsetnx(
                "tmp:purchase:trx:" + str(paymentId),
                "name",
                str(
                    fiatPayment.passthrough["first_name"]
                    + fiatPayment.passthrough["last_name"]
                ),
            )

            gw = Ccservice()
            gw.setLogin(fiat.secret)
            gw.setBilling(
                fiatPayment.passthrough["first_name"],
                fiatPayment.passthrough["last_name"],
                "Funded Forex",
                fiatPayment.payment["address1"],
                "",
                fiatPayment.payment["city"],
                fiatPayment.payment["state"],
                fiatPayment.payment["zip"],
                "US",
                "555-555-5555",
                "555-555-5556",
                fiatPayment.passthrough["email"],
                "fundedforex.com",
            )
            gw.setShipping(
                fiatPayment.passthrough["first_name"],
                fiatPayment.passthrough["last_name"],
                "Funded Forex",
                fiatPayment.payment["address1"],
                "",
                fiatPayment.payment["city"],
                fiatPayment.payment["state"],
                fiatPayment.payment["zip"],
                "US",
                fiatPayment.passthrough["email"],
            )
            gw.setOrder(
                str(order.trasactionId),
                fiatPayment.passthrough["item"],
                0,
                ip_address,
                order.tax,
                "PO1000",
            )

            gw.doSale(
                str(fiatPayment.passthrough["total"]),
                fiatPayment.payment["cnumber"],
                fiatPayment.payment["expiryMonth"] + fiatPayment.payment["expiryYear"],
                fiatPayment.payment["cvc"],
            )

            response = gw.responses
            paymentResponse = PaymentResponse(**response)

            redis_client.hsetnx(
                "tmp:purchase:trx:" + str(paymentId),
                "respose",
                str(json.dumps(paymentResponse.__json__())),
            )

            if paymentResponse.response == "1":

                order.paymentStatus = "paid"
                order.trasactionId = paymentResponse.transactionid
                order.orderStatus = "completed"

            else:
                return jsonify(response)

            ordersRepository.createOrder(order)

            purchase_data = redis_client.hgetall(f"tmp:purchase:user:{str(paymentId)}")
            purchase_dict = dict(purchase_data)
            passwordGen = PasswordService(16)
            password_dash = passwordGen.password_gen_http()
            dash_password = password_dash
            user = Users()

            email = purchase_dict["email"]
            validate_email = userRepository.CheckUserbyEmail(email)
            if validate_email == 0:

                user.given_name = purchase_dict["first_name"]
                user.family_name = purchase_dict["last_name"]
                user.mail = purchase_dict["email"]
                user.username = (
                    str(user.given_name[0]).lower() + str(user.family_name).lower()
                )
                user.password = dash_password
                user.createdBy = "system"
                user.totalAmount = 0
                user.totalComissionEarned = 0
                user.totalEarned = 0
                user.totalOrders = 0
                user.monthlyAmount = 0
                user.monthlyOrders = 0
                user.paidLastMonth = 0
                user.pendingpayment = 0
                secret_key = os.getenv("JWT_SECRET_KEY")
                digested = hmac.new(
                    secret_key.encode("utf-8"),
                    user.password.encode("utf-8"),
                    digestmod="sha256",
                ).digest()

                digest_hex = binascii.hexlify(digested).decode("utf-8")
                user.password = digest_hex
                passwordGen = PasswordService(8)
                password_dash = passwordGen.password_gen_http()
                email_code = password_dash
                user.email_code = email_code
                user.totalAmount = 0
                user.totalComissionEarned = 0
                user.totalEarned = 0
                user.totalOrders = 0
                user.monthlyAmount = 0
                user.monthlyOrders = 0
                user.paidLastMonth = 0
                user.pendingpayment = 0

                userRepository.createUser(user)

                getUser = userRepository.getUserbyMail(email)
                db_rol_service = RolsRepository()
                rolId = db_rol_service.getRolbyName("client")
                # Create rol in database
                db_rol_service.createUserRol(getUser.id, rolId.id)

            getUser = userRepository.getUserbyMail(email)
            priceRateRepository = PriceRatesRepository()
            phasesRepository = PhasesRepository()

            membership = membershipsRepository.getMembershipbyId(
                purchase_dict["membershipId"]
            )

            phases = phasesRepository.getFirstPhasebyMembershipId(
                purchase_dict["membershipId"]
            )
            priceRate = priceRateRepository.getPriceRatebyId(
                purchase_dict["priceRateId"]
            )

            today = datetime.date.today()
            formatted_date = today.strftime("%Y-%m-%d")
            order = ordersRepository.getOrderPaymentId(str(paymentId))
            order.userId = getUser.id
            formatted_id = order.trasactionId.zfill(6)

            replaceable = [
                os.getenv("CIA"),
                str(order.trasactionId),
                formatted_date,
                getUser.given_name + " " + getUser.family_name,
                getUser.mail,
                membership.name,
                str(order.unitPrice),
                str(order.tax),
                str(order.total),
                str(order.total),
            ]
            body = challengeCerficateRepository.getChallengeCerficatebyName(
                "invoice"
            ).template
            body = body.replace("{{cia}}", replaceable[0])
            body = body.replace("{{orderid}}", replaceable[1])
            body = body.replace("{{date}}", replaceable[2])
            body = body.replace("{{clientname}}", replaceable[3])
            body = body.replace("{{clientemail}}", replaceable[4])
            body = body.replace("{{item}}", replaceable[5])
            body = body.replace("{{ammount}}", replaceable[6])
            body = body.replace("{{tax}}", replaceable[7])
            body = body.replace("{{sub}}", replaceable[8])
            body = body.replace("{{total}}", replaceable[9])
            options = {
                "orientation": "portrait",
                "page-size": "A4",
                "margin-top": "10mm",
                "margin-right": "10mm",
                "margin-bottom": "10mm",
                "margin-left": "10mm",
            }
            # wkhtml_path = pdfkit.configuration(
            #   wkhtmltopdf="C:/Program Files/wkhtmltopdf/bin/wkhtmltopdf.exe"
            # )
            # configuration=wkhtml_path,
            pdf = pdfkit.from_string(
                input=body,
                options=options,
            )
            order.invoiceFile = pdf
            order.asInvoice = True
            order.paymentStatus = "paid"
            order.orderStatus = "completed"
            ordersRepository.updateOrder(order)

            ordersUser = OrdersUser()
            metatraderApiService = MetatraderApiService()
            passwordGen = PasswordService(8)
            password = passwordGen.password_gen_http()
            pas = str(password)
            phases.group = str(phases.group)
            mtUserModel = MtUserModel(
                str(pas),
                str(pas),
                phases.group,
                str(
                    membership.name
                    + "-"
                    + getUser.given_name
                    + " "
                    + getUser.family_name
                ),
                str(getUser.mail),
                membership.name,
                int(phases.available_Leverage),
                str(getUser.given_name),
                str(getUser.family_name),
                None,
            )
            brokerRepository = BrokerRepository()
            brokerId = brokerRepository.getBrokerDefault().id
            mtuserAdd = metatraderApiService.userAdd(mtUserModel, str(brokerId))

            if mtuserAdd["login"] != 0:
                metatraderApiService.addBalance(
                    mtuserAdd["login"],
                    float(priceRate.account_size),
                    str(brokerId),
                )
                metatraderApiService.enableAccount(
                    mtuserAdd["login"],
                    False,
                    False,
                    False,
                    True,
                    str(brokerId),
                )
                redis_client.rpush("logins", mtuserAdd["login"])
                loginInfo = LoginInfo()
                loginInfo.Phase_Id = phases.id
                loginInfo.Challenge_id = membership.id
                loginInfo.Initial_date = datetime.datetime.now().strftime("%Y-%m-%d")
                loginInfo.Account_size = priceRate.account_size
                loginInfo.Balance_top = priceRate.account_size
                loginInfo.Balance_buttom = priceRate.account_size
                loginInfo.Equity = priceRate.account_size
                loginInfo.Profit_target = phases.profit_target
                loginInfo.Daily_draw_down = phases.daily_max_loss
                loginInfo.Overall_draw_down = phases.overal_max_loss
                loginInfo.Profit_target_perc = 0
                loginInfo.Daily_draw_down_perc = 0
                loginInfo.Overall_draw_down_perc = 0
                loginInfo.GrossProfit = 0

                for key, value in loginInfo.__dict__.items():
                    redis_client.hsetnx(mtuserAdd["login"], key, str(value))

                ordersUser.orderId = order.id
                ordersUser.userId = order.userId
                ordersUser.balance = priceRate.account_size
                ordersUser.currentPhase = 1
                ordersUser.login = mtuserAdd["login"]
                ordersUser.asTradingNew = True
                ordersUser.asTradingWeekend = True
                ordersUser.trades = 0
                ordersUser.membershipsId = membership.id
                ordersUser.accountSize = float(priceRate.account_size)
                ordersRepository.createUserOrder(ordersUser)

                mtAccountRepository = MtAccountRepository()
                mtAccounts = MtAccounts()
                mtAccounts.group = phases.group
                mtAccounts.initial_balance = float(priceRate.account_size)
                mtAccounts.isLive = False
                mtAccounts.levarage = int(phases.available_Leverage)
                mtAccounts.login = mtuserAdd["login"]
                mtAccounts.password = str(pas)
                mtAccounts.userId = getUser.id
                mtAccounts.createdBy = getUser.username
                mtAccounts.updatedBy = getUser.username
                mtAccounts.membershipId = membership.id
                mtAccountRepository.createMtAccount(mtAccounts)
                brokerRepository = BrokerRepository()
                broker = brokerRepository.getBrokerDefault()

                replaceable = [
                    getUser.username,
                    dash_password,
                    broker.server,
                    str(mtuserAdd["login"]),
                    str(mtuserAdd["password"]),
                ]
                notificationPubSub = NotificationPubSub()
                notificationPubSub.obj = {
                    "mail": getUser.mail,
                    "obj": replaceable,
                }
                notificationPubSub.subject = "welcome"
                notificationPubSub.type = "smtp"

                notification = json.dumps(notificationPubSub.__json__())
                pubSubService = PubSubService()
                pubSubService.publishChannel("app:notifications", notification)
                if order.affiliateCode != None:
                    levels = Levels()
                    levels.buildCommissionSystem(order.affiliateCode, order.total)

        message = jsonify({"result": format(f"order created")})
        result = make_response(message, 201)
        return result


class TransaccionedController(Resource):
    def post(self):
        data = request.get_json()
        replace_mail = ""

        redis_client = Redis(
            host=os.getenv("REDIS_SERVER"),
            port=os.getenv("REDIS_PORT"),
            username=os.getenv("REDIS_USER"),
            password=os.getenv("REDIS_PASSWORD"),
            decode_responses=True,
        )

        ordersRepository = OrdersRepository()
        userRepository = UsersRepository()
        challengeCerficateRepository = ChallengeCerficateRepository()
        membershipsRepository = MembershipsRepository()
        passwordGen = PasswordService(16)

        transsacioned = Transsacioned(**data)

        purchase_data = redis_client.hgetall(
            f"tmp:purchase:user:{transsacioned.invoice['notes']}"
        )
        purchase_dict = dict(purchase_data)

        passwordGen = PasswordService(16)
        password_dash = passwordGen.password_gen_http()
        dash_password = password_dash

        user = Users()
        email = purchase_dict["email"]
        validate_email = userRepository.CheckUserbyEmail(email)
        if validate_email == 0:

            user.given_name = purchase_dict["first_name"]
            user.family_name = purchase_dict["last_name"]
            user.username = (
                str(user.given_name[0]).lower() + str(user.family_name).lower()
            )

            user.password = dash_password
            user.createdBy = "system"
            secret_key = os.getenv("JWT_SECRET_KEY")
            digested = hmac.new(
                secret_key.encode("utf-8"),
                user.password.encode("utf-8"),
                digestmod="sha256",
            ).digest()

            digest_hex = binascii.hexlify(digested).decode("utf-8")
            user.password = digest_hex
            passwordGen = PasswordService(8)
            password_dash = passwordGen.password_gen_http()
            email_code = password_dash
            user.email_code = email_code
            userRepository.createUser(user)

            getUser = userRepository.getUserbyMail(email)
            db_rol_service = RolsRepository()
            rolId = db_rol_service.getRolbyName("client")
            # Create rol in database
            db_rol_service.createUserRol(getUser.id, rolId.id)

        getUser = userRepository.getUserbyMail(email)
        priceRateRepository = PriceRatesRepository()
        phasesRepository = PhasesRepository()

        membership = membershipsRepository.getMembershipbyId(
            purchase_dict["membershipId"]
        )

        phases = phasesRepository.getFirstPhasebyMembershipId(
            purchase_dict["membershipId"]
        )
        priceRate = priceRateRepository.getPriceRatebyId(purchase_dict["priceRateId"])

        today = datetime.date.today()
        formatted_date = today.strftime("%Y-%m-%d")
        order = ordersRepository.getOrderPaymentId(str(transsacioned.invoice["notes"]))
        order.userId = getUser.id
        formatted_id = order.trasactionId.zfill(6)

        replaceable = [
            os.getenv("CIA"),
            str(order.trasactionId),
            formatted_date,
            getUser.given_name + " " + getUser.family_name,
            getUser.mail,
            membership.name,
            str(order.unitPrice),
            str(order.tax),
            str(order.total),
            str(order.total),
        ]
        body = challengeCerficateRepository.getChallengeCerficatebyName(
            "invoice"
        ).template
        body = body.replace("{{cia}}", replaceable[0])
        body = body.replace("{{orderid}}", replaceable[1])
        body = body.replace("{{date}}", replaceable[2])
        body = body.replace("{{clientname}}", replaceable[3])
        body = body.replace("{{clientemail}}", replaceable[4])
        body = body.replace("{{item}}", replaceable[5])
        body = body.replace("{{ammount}}", replaceable[6])
        body = body.replace("{{tax}}", replaceable[7])
        body = body.replace("{{sub}}", replaceable[8])
        body = body.replace("{{total}}", replaceable[9])
        options = {
            "orientation": "portrait",
            "page-size": "A4",
            "margin-top": "10mm",
            "margin-right": "10mm",
            "margin-bottom": "10mm",
            "margin-left": "10mm",
        }
        # wkhtml_path = pdfkit.configuration(
        #    wkhtmltopdf="C:/Program Files/wkhtmltopdf/bin/wkhtmltopdf.exe"
        # )
        # configuration=wkhtml_path,
        pdf = pdfkit.from_string(
            input=body,
            options=options,
        )
        order.invoiceFile = pdf
        order.asInvoice = True
        order.paymentStatus = "paid"
        order.orderStatus = "completed"

        ordersRepository.updateOrder(order)
        ordersUser = OrdersUser()
        metatraderApiService = MetatraderApiService()
        passwordGen = PasswordService(8)
        password = passwordGen.password_gen_http()
        pas = str(password)
        phases.group = str(phases.group)
        mtUserModel = MtUserModel(
            str(pas),
            str(pas),
            phases.group,
            str(membership.name + "-" + getUser.given_name + " " + getUser.family_name),
            str(getUser.mail),
            membership.name,
            int(phases.available_Leverage),
            str(getUser.given_name),
            str(getUser.family_name),
            None,
        )
        brokerRepository = BrokerRepository()
        brokerId = brokerRepository.getBrokerDefault().id
        mtuserAdd = metatraderApiService.userAdd(mtUserModel, str(brokerId))

        if mtuserAdd is not None:
            if mtuserAdd["login"] != 0:
                metatraderApiService.addBalance(
                    mtuserAdd["login"],
                    float(priceRate.account_size),
                    str(brokerId),
                )
                metatraderApiService.enableAccount(
                    mtuserAdd["login"],
                    False,
                    False,
                    False,
                    True,
                    str(brokerId),
                )
            redis_client.rpush("logins", mtuserAdd["login"])
            loginInfo = LoginInfo()
            loginInfo.Phase_Id = phases.id
            loginInfo.Challenge_id = membership.id
            loginInfo.Initial_date = datetime.datetime.now().strftime("%Y-%m-%d")
            loginInfo.Account_size = priceRate.account_size
            loginInfo.Balance_top = priceRate.account_size
            loginInfo.Balance_buttom = priceRate.account_size
            loginInfo.Equity = priceRate.account_size
            loginInfo.Profit_target = phases.profit_target
            loginInfo.Daily_draw_down = phases.daily_max_loss
            loginInfo.Overall_draw_down = phases.overal_max_loss
            loginInfo.Profit_target_perc = 0
            loginInfo.Daily_draw_down_perc = 0
            loginInfo.Overall_draw_down_perc = 0
            loginInfo.GrossProfit = 0

            for key, value in loginInfo.__dict__.items():
                redis_client.hsetnx(mtuserAdd["login"], key, str(value))

            ordersUser.orderId = order.id
            ordersUser.userId = getUser.id
            ordersUser.balance = priceRate.account_size
            ordersUser.currentPhase = 1
            ordersUser.login = mtuserAdd["login"]
            ordersUser.asTradingNew = True
            ordersUser.asTradingWeekend = True
            ordersUser.trades = 0
            ordersUser.membershipsId = membership.id
            ordersUser.accountSize = float(priceRate.account_size)
            ordersRepository.createUserOrder(ordersUser)

            mtAccountRepository = MtAccountRepository()
            mtAccounts = MtAccounts()
            mtAccounts.group = phases.group
            mtAccounts.initial_balance = float(priceRate.account_size)
            mtAccounts.isLive = False
            mtAccounts.levarage = int(phases.available_Leverage)
            mtAccounts.login = mtuserAdd["login"]
            mtAccounts.password = str(pas)
            mtAccounts.userId = getUser.id
            mtAccounts.createdBy = getUser.username
            mtAccounts.updatedBy = getUser.username
            mtAccounts.membershipId = membership.id
            mtAccountRepository.createMtAccount(mtAccounts)
            brokerRepository = BrokerRepository()
            broker = brokerRepository.getBrokerDefault()

            replaceable = [
                getUser.username,
                dash_password,
                broker.server,
                str(mtuserAdd["login"]),
                str(mtuserAdd["password"]),
            ]
            notificationPubSub = NotificationPubSub()
            notificationPubSub.obj = {"mail": getUser.mail, "obj": replaceable}
            notificationPubSub.subject = "welcome"
            notificationPubSub.type = "smtp"

            notification = json.dumps(notificationPubSub.__json__())
            pubSubService = PubSubService()
            pubSubService.publishChannel("app:notifications", notification)

            if order.affiliateCode != None:
                levels = Levels()
                levels.buildCommissionSystem(order.affiliateCode, order.total)

            message = jsonify({"result": format(f"user created")})
            result = make_response(message, 201)
            return result


class GiveAwayController(Resource):

    def post(self):
        redis_client = Redis(
            host=os.getenv("REDIS_SERVER"),
            port=os.getenv("REDIS_PORT"),
            username=os.getenv("REDIS_USER"),
            password=os.getenv("REDIS_PASSWORD"),
            decode_responses=True,
        )

        ordersRepository = OrdersRepository()
        giveawayRepository = GiveawayRepository()
        userRepository = UsersRepository()
        challengeCerficateRepository = ChallengeCerficateRepository()
        passwordGen = PasswordService(16)

        user = Users()

        data = request.get_json()
        user = userRepository.getUserbyUserName(data["username"])
        userValidation = giveawayRepository.isUsedGiveaway(data["code"], user.id)

        if userValidation > 0:
            message = jsonify(
                {
                    "result": format(
                        f"the user is created with this giveaway, please contact, your administrator"
                    )
                }
            )
            result = make_response(message, 205)
            return result
        giveaway = Giveaway()
        giveaway = giveawayRepository.getGiveawaybyCode(data['code'])

        order: Orders = Orders()
        order.orderStatus = "completed"
        order.orderType = "giveaway"
        order.paymentStatus = "claimed"
        order.items = "Free Launch"
        order.details = "Chellenge"
        order.couponCode = data["code"]
        order.paymentId = "NA"
        order.paymentMethod = "coupon"
        order.termsAccept = True
        order.affiliateCode = user.username_referral_link
        order.total = 0.00
        order.tax = 0.00
        order.discount = 0.00
        order.userId = user.id
        order.asCoupon = True
        order.createdBy = user.username
        order.updatedBy = user.username
        order.isActive = True
        order.createdAt = func.now()
        order.updatedAt = func.now()

        # update de user order with the user id and others
        ordersUser = OrdersUser()
        membershipsRepository = MembershipsRepository()

        priceRateRepository = PriceRatesRepository()
        membership = membershipsRepository.getMembershipbyType(giveaway['membershiptypeId'])

        phasesRepository = PhasesRepository()
        phases = phasesRepository.getFirstPhasebyMembershipId(membership.id)
        priceRate = priceRateRepository.getPriceRatebyId(
            giveaway['priceRatesId']
        )

        today = datetime.date.today()
        formatted_date = today.strftime("%Y-%m-%d")
        new_id = str(int(ordersRepository.getLastOrderId()))
        formatted_id = new_id.zfill(6)
        order.trasactionId = formatted_id

        replaceable = [
            os.getenv("CIA"),
            str(order.trasactionId),
            formatted_date,
            user.given_name + " " + user.family_name,
            user.mail,
            membership.name,
            str(0),
            str(0),
            str(0),
            str(0),
        ]
        body = challengeCerficateRepository.getChallengeCerficatebyName(
            "invoice"
        ).template
        body = body.replace("{{cia}}", replaceable[0])
        body = body.replace("{{orderid}}", replaceable[1])
        body = body.replace("{{date}}", replaceable[2])
        body = body.replace("{{clientname}}", replaceable[3])
        body = body.replace("{{clientemail}}", replaceable[4])
        body = body.replace("{{item}}", replaceable[5])
        body = body.replace("{{ammount}}", replaceable[6])
        body = body.replace("{{tax}}", replaceable[7])
        body = body.replace("{{sub}}", replaceable[8])
        body = body.replace("{{total}}", replaceable[9])
        options = {
            "orientation": "portrait",
            "page-size": "A4",
            "margin-top": "10mm",
            "margin-right": "10mm",
            "margin-bottom": "10mm",
            "margin-left": "10mm",
        }
        wkhtml_path = pdfkit.configuration(
           # wkhtmltopdf="C:/Program Files/wkhtmltopdf/bin/wkhtmltopdf.exe"
         )
        # configuration=wkhtml_path,
        pdf = pdfkit.from_string(
            configuration=wkhtml_path,
            input=body,
            options=options,
        )
        order.invoiceFile = pdf
        order.asInvoice = True
        ordersRepository.createOrder(order)
        order_id = ordersRepository.getOrderBytrasactionId(formatted_id)
        giveawayRepository.registerCoupon(data["code"], user.id, order_id.id)

        metatraderApiService = MetatraderApiService()
        passwordGen = PasswordService(8)
        password = passwordGen.password_gen_http()
        pas = str(password)
        phases.group = str(phases.group)
        mtUserModel = MtUserModel(
            str(pas),
            str(pas),
            phases.group,
            str(membership.name + "-" + user.given_name + " " + user.family_name),
            str(user.mail),
            membership.name,
            int(phases.available_Leverage),
            str(user.given_name),
            str(user.family_name),
            None,
        )
        brokerRepository = BrokerRepository()
        brokerId = brokerRepository.getBrokerDefault().id
        mtuserAdd = metatraderApiService.userAdd(mtUserModel, str(brokerId))
        print(mtuserAdd)

        if mtuserAdd["login"] != 0:
            metatraderApiService.addBalance(
                mtuserAdd["login"],
                float(priceRate.account_size),
                str(brokerId),
            )
            metatraderApiService.enableAccount(
                mtuserAdd["login"],
                False,
                False,
                False,
                True,
                str(brokerId),
            )
            redis_client.rpush("logins", mtuserAdd["login"])
            loginInfo = LoginInfo()
            loginInfo.Phase_Id = phases.id
            loginInfo.Challenge_id = membership.id
            loginInfo.Initial_date = datetime.datetime.now().strftime("%Y-%m-%d")
            loginInfo.Account_size = priceRate.account_size
            loginInfo.Balance_top = priceRate.account_size
            loginInfo.Balance_buttom = priceRate.account_size
            loginInfo.Equity = priceRate.account_size
            loginInfo.Profit_target = phases.profit_target
            loginInfo.Daily_draw_down = phases.daily_max_loss
            loginInfo.Overall_draw_down = phases.overal_max_loss
            loginInfo.Profit_target_perc = 0
            loginInfo.Daily_draw_down_perc = 0
            loginInfo.Overall_draw_down_perc = 0
            loginInfo.GrossProfit = 0

            for key, value in loginInfo.__dict__.items():
                redis_client.hsetnx(mtuserAdd["login"], key, str(value))

            ordersUser.orderId = order_id.id
            ordersUser.userId = user.id
            ordersUser.balance = priceRate.account_size
            ordersUser.currentPhase = 1
            ordersUser.login = mtuserAdd["login"]
            ordersUser.asTradingNew = True
            ordersUser.asTradingWeekend = True
            ordersUser.trades = 0
            ordersUser.membershipsId = membership.id
            ordersUser.accountSize = float(priceRate.account_size)
            ordersRepository.createUserOrder(ordersUser)

        mtAccountRepository = MtAccountRepository()
        mtAccounts = MtAccounts()
        mtAccounts.group = phases.group
        mtAccounts.initial_balance = float(priceRate.account_size)
        mtAccounts.isLive = False
        mtAccounts.levarage = int(phases.available_Leverage)
        mtAccounts.login = mtuserAdd["login"]
        mtAccounts.password = str(pas)
        mtAccounts.userId = user.id
        mtAccounts.createdBy = user.username
        mtAccounts.updatedBy = user.username
        mtAccounts.membershipId = membership.id
        mtAccountRepository.createMtAccount(mtAccounts)
        brokerRepository = BrokerRepository()
        broker = brokerRepository.getBrokerDefault()

        replaceable = [
            user.username,
            "",
            broker.server,
            str(mtuserAdd["login"]),
            str(mtuserAdd["password"]),
        ]
        notificationPubSub = NotificationPubSub()
        notificationPubSub.obj = {"mail": user.mail, "obj": replaceable}
        notificationPubSub.subject = "welcome"
        notificationPubSub.type = "smtp"

        notification = json.dumps(notificationPubSub.__json__())
        pubSubService = PubSubService()
        pubSubService.publishChannel("app:notifications", notification)

        message = jsonify({"result": format(f"user created")})
        result = make_response(message, 201)
        return result
