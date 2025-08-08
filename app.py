# Using flask to make an api
# import necessary libraries and functions
from datetime import timedelta, timezone
import datetime
from flask import Flask, jsonify, render_template, request, jsonify
from flask_restful import Api
from flask_redis import FlaskRedis
from flask import Flask, g
import json

from dotenv import load_dotenv
import os
import sys
from flask_cors import CORS
from threading import Thread
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    get_jwt,
    get_jwt_identity,
    jwt_required,
    set_access_cookies,
)
from redis import Redis
from controller.brandingController import BrandingController
from controller.certificateController import CertificateController
from controller.emailTemplateController import EmailTemplateController
from controller.financialController import FinancialController
from controller.giveAwayAdmController import GiveAwayAdmController
from controller.redisController import RedisController
from controller.refundController import RefundController
from entities.Notifications.NotificationPubSub import NotificationPubSub
from model.MtAccounts.balancequity import BalancEquity
from model.Users.users import Users

from controller.addonController import AddonController

from controller.affiliatesController import AffiliatesController
from controller.brokerController import BrokerController
from controller.challengeCerficateController import ChallengeCerficateController
from controller.couponController import CouponController
from controller.dashboardController import DashboardController, MetricsController
from controller.emailController import EmailController
from controller.kycController import KycController
from controller.logHandlerController import LogHandlerController
from controller.loginController import LoginController
from controller.membershipController import (
    MembershipController,
    MembershipTypeController,
)
from controller.mtAccountController import MtAccountController
from controller.mtGroupController import MtGroupController
from controller.dxtAccountController import DxtAccountController
from controller.multiLevelController import MultiLevelController
from controller.notificationsController import NotificationsController
from controller.ordersController import OrdersController

from controller.paymentMethodController import PaymentMethodController
from controller.permissionsController import PermissionsController
from controller.priceRatesController import PriceRatesController
from controller.purchaseController import (
    GiveAwayController,
    PurchaseController,
    TransaccionedController,
)
from controller.resetPasswordController import ResetPasswordController
from controller.rolController import RolController
from controller.settingController import SettingController
from controller.signupController import SignupController
from controller.smtpConfigController import SmtpConfigController

from controller.ticketsController import TicketsController
from controller.tierController import TierController, TierGroupsController
from controller.transactionsController import TransactionsController
from controller.userController import UserController, UserRequestController
from controller.withdrawalsController import WithdrawalsController
from flask_caching import Cache

from repositories.BaseRepository import BaseRepository
from repositories.MtAccounts.BalanceEquityRepository import BalanceEquityRepository
from services.metatrader.metatraderapiService import MetatraderApiService
from repositories.Brokers.BrokerRepository import BrokerRepository
from services.notificationhub.notificationService import NotificationService
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager

import utils.transport
import utils.session
sys.path.append(os.path.split(os.getcwd())[0])

load_dotenv()

SWAGGER_URL = "/swagger"
API_URL = "/static/docs.json"
AUTH0_DOMAIN = os.getenv("AUTH0_DOMAIN")
API_IDENTIFIER = os.getenv("API_IDENTIFIER")
ALGORITHMS = os.getenv("ALGORITHMS")

config = {
    "DEBUG": True,  # some Flask specific configs
    "CACHE_TYPE": "SimpleCache",  # Flask-Caching related configs
    "CACHE_DEFAULT_TIMEOUT": 300,
}


# creating a Flask app
app = Flask(__name__)
api = Api(app)
redis_store = FlaskRedis(app)

app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
app.config["JWT_ALGORITHM"] = "HS256"
app.config["JWT_TOKEN_LOCATION"] = ["headers", "cookies", "json", "query_string"]
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=25)
app.config["JWT_REFRESH_TOKEN_EXPIRES"] = timedelta(days=15)

jwt = JWTManager(app)
cache = Cache(config=config)
cache.init_app(app)

api.add_resource(BrandingController, "/admin/branding")
api.add_resource(RolController, "/admin/rols")
api.add_resource(RedisController, "/redis")
api.add_resource(LoginController, "/login")
api.add_resource(SignupController, "/signup")
api.add_resource(MetricsController, "/metrics")
api.add_resource(DashboardController, "/dashboard")
api.add_resource(MembershipController, "/admin/membership")
api.add_resource(MembershipTypeController, "/admin/membership/type")
api.add_resource(PriceRatesController, "/admin/pricerates")

api.add_resource(TierController, "/admin/tier")
api.add_resource(TierGroupsController, "/admin/tiergroup")
api.add_resource(MultiLevelController, "/admin/multilevel")
api.add_resource(AffiliatesController, "/affiliates")
api.add_resource(CouponController, "/coupons")
api.add_resource(LogHandlerController, "/loghandler")
api.add_resource(MtAccountController, "/mtaccount")
api.add_resource(DxtAccountController, "/dxtaccount")
api.add_resource(MtGroupController, "/admin/mtgroup")
api.add_resource(UserController, "/admin/users")
api.add_resource(NotificationsController, "/notifications")
api.add_resource(OrdersController, "/orders")
api.add_resource(AddonController, "/admin/addons")
api.add_resource(KycController, "/kyc")
api.add_resource(PurchaseController, "/purchase")
api.add_resource(GiveAwayController, "/giveaway")
api.add_resource(TransaccionedController, "/callback/transactions")
api.add_resource(GiveAwayAdmController, "/admin/giveaway")

api.add_resource(PermissionsController, "/admin/permissions")
api.add_resource(ResetPasswordController, "/admin/resetpassword")
api.add_resource(TicketsController, "/tickets")
api.add_resource(TransactionsController, "/transactions")
api.add_resource(WithdrawalsController, "/withdrawals")
api.add_resource(RefundController, "/refunds")
api.add_resource(BrokerController, "/admin/broker")
api.add_resource(ChallengeCerficateController, "/admin/challengeCertificate")
api.add_resource(CertificateController, "/certificate")
api.add_resource(PaymentMethodController, "/admin/paymentMethod")
api.add_resource(SmtpConfigController, "/admin/smtpConfig")
api.add_resource(EmailController, "/admin/emailsend")
api.add_resource(SettingController, "/admin/settings")
api.add_resource(UserRequestController, "/admin/user/request")
api.add_resource(EmailTemplateController, "/admin/emailtemplate")
api.add_resource(FinancialController, "/admin/financial-metrics")


CORS(app, resources={r"/*": {"origins": "*"}})

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35
# engine.pool_preheat = True
# engine.pool_timeout = 300
#
# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session(expire_on_commit=False)
# db_session = Session()
#
# def get_session():
#    if not hasattr(g, 'session'):
#        g.session = Session()
#    return g.session
#
# app.teardown_appcontext
# def close_db(exception):
#    if hasattr(g, 'session'):
#        g.session.close()
#
# app.before_request = get_session


@jwt.user_identity_loader
def user_identity_lookup(user):
    return user.id


@jwt.user_lookup_loader
def user_lookup_callback(_jwt_header, jwt_data):
    identity = jwt_data["sub"]
    return Users.query.filter_by(id=identity).one_or_none()


@app.after_request
def refresh_expiring_jwts(response):
    try:
        exp_timestamp = get_jwt()["exp"]
        now = datetime.now(timezone.utc)
        target_timestamp = datetime.timestamp(now + timedelta(minutes=25))
        if target_timestamp > exp_timestamp:
            access_token = create_access_token(identity=get_jwt_identity())
            set_access_cookies(response, access_token)
        return response
    except (RuntimeError, KeyError):
        # Case where there is not a valid JWT. Just return the original response
        return response


@app.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh():
    identity = get_jwt_identity()
    access_token = create_access_token(identity=identity)
    return jsonify(access_token=access_token)


@app.route("/api/docs")
def get_docs():
    print("sending docs")
    return render_template("swaggerui.html")


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":

        data = "liveness Probe"
        return jsonify({"data": data})


def subscribe_to_redis_pubsub():
    # Conexión a Redis
    redis_client = Redis(
        host=os.getenv("REDIS_SERVER"),
        port=os.getenv("REDIS_PORT"),
        username=os.getenv("REDIS_USER"),
        password=os.getenv("REDIS_PASSWORD"),
        decode_responses=True,
    )

    # Suscripción al canal
    pubsub = redis_client.pubsub()
    pubsub.subscribe(
        "app:notifications",
        "app:challenge",
        "app:system",
        "app:equity",
    )

    # Procesamiento de mensajes
    for message in pubsub.listen():
        if message["type"] == "message":
            if message["channel"] == "app:notifications":
                request = json.loads(message["data"])
                data = NotificationPubSub(**request)
                if data.type == "smtp":
                    notificationService = NotificationService(
                        data.type, data.subject, data.obj
                    )
                    notificationService.buildPublish()

            if message["channel"] == "app:challenge":
                request = json.loads(message["data"])
                data = NotificationPubSub(**request)
                metatraderApiService = MetatraderApiService()
                brokerRepository = BrokerRepository()
                broker = brokerRepository.getBrokerDefault()
                metatraderApiService.disbleAccount(data.obj["login"], broker.id)

            if message["channel"] == "app:equity":
                request = json.loads(message["data"])
                data = NotificationPubSub(**request)
                balancEquity = BalancEquity(**data.obj)
                balanceEquityRepository = BalanceEquityRepository()
                balanceEquityRepository.createBalancEquity(balancEquity)

            if message["channel"] == "app:system":
                request = json.loads(message["data"])
                data = NotificationPubSub(**request)
                #if data.subject=='rules' and data.obj["update"]:
                    



thread = Thread(target=subscribe_to_redis_pubsub)
thread.start()
# driver function
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)
