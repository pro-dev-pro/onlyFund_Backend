from datetime import datetime, timedelta, timezone
import json
from handlers.Encrypt import EncryptUtil
from model.Users.users import Users
from model.Orders.ordersUser import OrdersUser
from model.Memberships.memberships import Memberships

from model.DxtAccounts.dxtAccounts import DxtAccounts
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
from redis import Redis
import os
import sys

from repositories.DxtAccounts.IDxtAccountRepository import IDxtAccountRepository
from repositories.Brokers.BrokerRepository import BrokerRepository
from repositories.Memberships.MembershipsRepository import MembershipsRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

class DxtAccountRepository(IDxtAccountRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createDxtAccount(self, dxtAccount: DxtAccounts):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            dxtAccount.password = encrypt.encode_base64(dxtAccount.password)
            session.add(dxtAccount)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating Dxt account: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    