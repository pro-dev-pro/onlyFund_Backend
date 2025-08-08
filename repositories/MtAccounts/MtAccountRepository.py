from datetime import datetime, timedelta, timezone
import json
from entities.MtAccounts.LoginInfo import LoginInfo
from entities.MtAccounts.MTAccountView import MTAccountView
from entities.Orders.OrderModel import MeMtAccounts
from model.Orders.ordersUser import OrdersUser
from model.Memberships.memberships import Memberships
from handlers.Encrypt import EncryptUtil
from model.Users.users import Users

from model.MtAccounts.mtAccounts import MtAccounts
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
from redis import Redis
import os
import sys
from repositories.Brokers.BrokerRepository import BrokerRepository
from repositories.Memberships.MembershipsRepository import MembershipsRepository
from repositories.MtAccounts.IMtAccountRepository import IMtAccountRepository
from services.metatrader.metatraderapiService import MetatraderApiService

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35
# engine.pool_preheat = True
# engine.pool_timeout = 300


def to_list_memt(obj):
    return {
        "accountSize": str(obj.accountSize),
        "balance": str(obj.balance),
        "status": obj.status,
        "trades": str(obj.trades),
        "challenge": obj.challenge,
        "login": obj.login,
    }


def to_list_json(obj):
    return {
        "id": obj.id,
        "login": obj.login,
        "group": obj.group,
        "initial_balance": str(obj.initial_balance),
        "levarage": obj.levarage,
        "isLive": obj.isLive,
        "userId": obj.userId,
        "membershipId": obj.membershipId,
        "isActive": obj.isActive,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
    }


def to_list_view_json(obj):
    return {
        "id": obj.id,
        "login": obj.login,
        "group": obj.group,
        "initial_balance": obj.initial_balance,
        "levarage": obj.levarage,
        "isLive": obj.isLive,
        "userId": obj.userId,
        "membershipId": obj.membershipId,
        "challengeName": obj.challengeName,
        "isActive": obj.isActive,
        "createdAt": obj.createdAt,
        "updatedAt": obj.updatedAt,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
    }


class MtAccountRepository(IMtAccountRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createMtAccount(self, mtAccount: MtAccounts):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            mtAccount.password = encrypt.encode_base64(mtAccount.password)
            session.add(mtAccount)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating Mt account: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateMtAccount(self, mtAccount: MtAccounts):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            old_mtAccount = session.query(MtAccounts).filter_by(id=mtAccount.id).first()
            old_mtAccount.login = mtAccount.login
            old_mtAccount.password = encrypt.encode_base64(mtAccount.password)
            old_mtAccount.initial_balance = mtAccount.initial_balance
            old_mtAccount.isLive = mtAccount.isLive
            old_mtAccount.levarage = mtAccount.levarage
            old_mtAccount.userId = mtAccount.userId
            old_mtAccount.updatedBy = mtAccount.updatedBy
            old_mtAccount.updatedAt = func.now()
            old_mtAccount.isActive = mtAccount.isActive

            session.commit()
            return old_mtAccount
        except Exception as e:
            session.rollback()
            print(f"Error updating Mt Account: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteMtAccounts(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(MtAccounts).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting Mt account: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMtAccountbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(MtAccounts).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error deleting Mt account: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMtAccountbyLogin(self, login: str):
        session = self.cn.getSession()
        try:
            result = session.query(MtAccounts).filter_by(login=login).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error getting MT Account by login: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMtAccountbyUserId(self, id: str, isJson: bool):
        session = self.cn.getSession()
        try:
            membershipsRepository = MembershipsRepository()
            if isJson == True:
                listMtAccounts = session.query(MtAccounts).filter_by(userId=id).all()
                meMtAccounts = []
                for mtacc in listMtAccounts:
                    challengeName = membershipsRepository.getMembershipbyId(
                        mtacc.membershipId
                    ).name
                
                    login = mtacc.login
                    challengeName = challengeName
                    platform = "MT"

                    meMtAccounts.append({
                        "login": login,
                        "challengeName": challengeName,
                        "platform": platform
                    })
                for mtacc in listMtAccounts:
                    challengeName = membershipsRepository.getMembershipbyId(
                        mtacc.membershipId
                    ).name
                
                    login = mtacc.login
                    challengeName = challengeName
                    platform = "MT"

                    meMtAccounts.append({
                        "login": login,
                        "challengeName": challengeName,
                        "platform": platform
                    })
                # json_array_string = json.dumps(
                #     [to_list_view_json(obj) for obj in meMtAccounts]
                # )
                json_array_string = json.dumps(meMtAccounts)

                return json.loads(json_array_string)
            else:
                return session.query(MtAccounts).filter_by(userId=id).all()

        except Exception as e:
            session.rollback()
            print(f"Error getting MT account by User ID: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMtAccounts(self):
        session = self.cn.getSession()
        try:
            list = session.query(MtAccounts).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error getting Mt accounts: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMtAccountsbyUserId(self, id: str):
        session = self.cn.getSession()
        try:
            redis_client = Redis(
                host=os.getenv("REDIS_SERVER"),
                port=os.getenv("REDIS_PORT"),
                username=os.getenv("REDIS_USER"),
                password=os.getenv("REDIS_PASSWORD"),
                decode_responses=True,
            )
            membershipsRepository = MembershipsRepository()
            brokerRepository = BrokerRepository()
            metatraderApiService = MetatraderApiService()

            users = session.query(Users).filter_by(id=id).first()
            list = session.query(MtAccounts).filter_by(userId=users.id).all()
            accounts = []
            for mt in list:
                meMtAccounts = MeMtAccounts()
                challenge = (
                    session.query(OrdersUser)
                    .filter_by(userId=users.id, login=mt.login)
                    .first()
                )
                challengeName = membershipsRepository.getMembershipbyId(
                    challenge.membershipsId
                ).name
                hash_data = redis_client.hgetall(challenge.login)
                loginInfo = LoginInfo(**hash_data)

                brokerId = brokerRepository.getBrokerDefault()
                date_format = "%Y-%m-%d %H:%M:%S"
                fromdate = datetime.strptime(
                    loginInfo.Initial_date, "%Y-%m-%d"
                ) + timedelta(hours=0)
                fromdate = fromdate.strftime(date_format)
                utc_timezone = timezone(timedelta(hours=int(os.getenv("TMZ"))))
                todate = datetime.now().astimezone(utc_timezone)
                todate = todate.strftime(date_format)
                deals_result = metatraderApiService.getDealsbyLogin(
                    challenge.login,
                    fromdate,
                    todate,
                    brokerId.id,
                )

                filtered_trades_out = [
                    trade
                    for trade in deals_result
                    if trade["Entry"] == 1
                    and (trade["Action"] == 1 or trade["Action"] == 0)
                ]

                meMtAccounts.accountSize = loginInfo.Account_size
                meMtAccounts.balance = loginInfo.Balance_top
                meMtAccounts.status = challenge.currentPhase
                meMtAccounts.trades = len(filtered_trades_out)
                meMtAccounts.challenge = challengeName
                meMtAccounts.login = mt.login
                accounts.append(meMtAccounts)

            json_array_string = json.dumps([to_list_memt(obj) for obj in accounts])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error getting Mt accounts by User ID: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMtAccountsbyUsername(self, login: int, username: str):
        session = self.cn.getSession()
        try:
            users = session.query(Users).filter_by(username=username).first()
            mtAccounts = (
                session.query(MtAccounts)
                .filter_by(userId=users.id, login=login)
                .first()
            )
            return mtAccounts
        except Exception as e:
            session.rollback()
            print(f"Error getting Mt accounts by Username: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getFundedAccountsByUser(self, username: str):
        session = self.cn.getSession()
        try:
            users = session.query(Users).filter_by(username=username).first()
            funded = (
                session.query(MtAccounts)
                .filter_by(userId=users.id, isLive=True)
                .count()
            )
            return funded
        except Exception as e:
            session.rollback()
            print(f"Error getting Funded accounts by User: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMtAccountbyUsername(self, username: str):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            redis_client = Redis(
                host=os.getenv("REDIS_SERVER"),
                port=os.getenv("REDIS_PORT"),
                username=os.getenv("REDIS_USER"),
                password=os.getenv("REDIS_PASSWORD"),
                decode_responses=True,
            )
            users = session.query(Users).filter_by(username=username).first()
            mtAccont = session.query(MtAccounts).filter_by(userId=users.id).all()
           
            if mtAccont.count == 0:
                return []

            accounts = []
            for acc in mtAccont:

                mem = session.query(Memberships).filter_by(id=acc.membershipId).first()
                orderUser = session.query(OrdersUser).filter_by(userId=users.id).first()
                hash_data = redis_client.hgetall(acc.login)
                loginInfo = LoginInfo(**hash_data)
                if orderUser == None:
                    return []
                phase = ""
                if orderUser.phaseStatus == 0:
                    phase = "On Going"
                if orderUser.phaseStatus == 1:
                    phase = "Revision"
                if orderUser.phaseStatus == 2:
                    phase = "Failed"

                accounts.append(
                    {
                        "id": users.id,
                        "challange": mem.name,
                        "login": str(acc.login),
                        "type": acc.isLive,
                        "phaseStatus": orderUser.phaseStatus,
                        "password": encrypt.decode_base64(acc.password),
                        "accountSize": str(acc.initial_balance),
                        "actualBalance": str(loginInfo.Balance_top),
                        "status": str(phase),
                    }
                )
            return accounts
        except Exception as e:
            session.rollback()
            print(f"Error getting Mt account by username: {e}")
            return False
        finally:
            self.cn.closeSession(session)
