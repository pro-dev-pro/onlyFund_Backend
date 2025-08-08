from entities.MtAccounts.MtUserModel import MtUserModel
from dotenv import load_dotenv
from handlers.Encrypt import EncryptUtil
from model.Brokers.mtBroker import MtBroker
import os
import sys
import requests
from requests.auth import HTTPBasicAuth
from helpers.connectionDB import ConnectionDB

from model.Brokers.mtBrokerCon import MtBrokerCon

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session()

class MetatraderApiService:
    def __init__(self):
        self.cn = ConnectionDB()
        self.mt_url = os.getenv("MT_URL")


    def getAccount(self, login: str, brokerId: str):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            broker: MtBroker = (
                session.query(MtBroker).filter_by(id=brokerId, isDefault=True).first()
            )
            auth = HTTPBasicAuth(broker.login, encrypt.decode_base64(broker.password))

            url = f"{self.mt_url}/accounts?login={login}"
            headers = {"Content-Type": "application/json", "BrokerSever": broker.server}
            response = requests.get(url, auth=auth, headers=headers)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"error with message reason: {response.reason}.")
            return {"login": 0}
        except Exception as e:
            session.rollback()
            print(f"Error getting Mt account through service: {e}")
        finally:
            self.cn.closeSession(session)

    def getUser(self, login: str, brokerId: str):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            broker: MtBroker = (
                session.query(MtBroker).filter_by(id=brokerId, isDefault=True).first()
            )
            auth = HTTPBasicAuth(broker.login, encrypt.decode_base64(broker.password))

            url = f"{self.mt_url}/users?login={login}"
            headers = {"Content-Type": "application/json", "BrokerSever": broker.server}
            response = requests.get(url, auth=auth, headers=headers)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"error with message reason: {response.reason}.")
            return {"login": 0}
        except Exception as e:
            session.rollback()
            print(f"Error getting Mt user through service: {e}")
        finally:
            self.cn.closeSession(session)

    def userAdd(self, userAdd: MtUserModel, brokerId: str):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            broker: MtBroker = (
                session.query(MtBroker).filter_by(id=brokerId, isDefault=True).first()
            )
            session.close()
            auth = HTTPBasicAuth(broker.login, encrypt.decode_base64(broker.password))

            url = f"{self.mt_url}/users"
            headers = {"Content-Type": "application/json", "BrokerSever": broker.server}
            body = userAdd.__json__()
            response = requests.post(
                url, auth=auth, json=body, headers=headers, timeout=60
            )
            if response.status_code == 200:
                return response.json()
            else:
                print(f"error with message reason: {response.reason}.")
            return {"login": 0}
        except Exception as e:
            session.rollback()
            print(f"Error adding Mt account through service: {e}")
        finally:
            self.cn.closeSession(session)

    def userUpdate(self, userAdd: MtUserModel, brokerId: str):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            broker: MtBroker = (
                session.query(MtBroker).filter_by(id=brokerId, isDefault=True).first()
            )
            auth = HTTPBasicAuth(broker.login, encrypt.decode_base64(broker.password))

            url = f"{self.mt_url}/users"
            headers = {"Content-Type": "application/json", "BrokerSever": broker.server}
            body = userAdd.__json__()
            response = requests.put(url, auth=auth, json=body, headers=headers)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"error with message reason: {response.reason}.")
            return {"login": 0}
        except Exception as e:
            session.rollback()
            print(f"Error updating Mt user through service: {e}")
        finally:
            self.cn.closeSession(session)

    def disbleAccount(self, login: int, brokerId: str):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            broker: MtBroker = (
                session.query(MtBroker).filter_by(id=brokerId, isDefault=True).first()
            )
            auth = HTTPBasicAuth(broker.login, encrypt.decode_base64(broker.password))

            url = f"{self.mt_url}/users?disbleAccount=True"
            body = {"login": int(login)}
            headers = {"Content-Type": "application/json", "BrokerSever": broker.server}
            response = requests.patch(url, auth=auth, json=body, headers=headers)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"error with message reason: {response.reason}.")
            return {"login": 0}
        except Exception as e:
            session.rollback()
            #   print(f"Error disabling Mt account through service: {e}")
        finally:
            self.cn.closeSession(session)

    def addBalance(self, login: int, balance: float, brokerId: str):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            broker: MtBroker = (
                session.query(MtBroker).filter_by(id=brokerId, isDefault=True).first()
            )
            auth = HTTPBasicAuth(broker.login, encrypt.decode_base64(broker.password))

            url = f"{self.mt_url}/users?addBalance=True"
            body = {"login": int(login), "balance": float(balance)}
            headers = {"Content-Type": "application/json", "BrokerSever": broker.server}
            response = requests.patch(url, auth=auth, json=body, headers=headers)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"error with message reason: {response.reason}.")
            return {"login": 0}
        except Exception as e:
            session.rollback()
            print(f"Error adding balance to Mt account through service: {e}")
        finally:
            self.cn.closeSession(session)

    def enableAccount(
        self,
        login: int,
        all: bool,
        single: bool,
        expert: bool,
        trailing: bool,
        brokerId: str,
    ):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()

            if all == None:
                all = "false"
            if single == None:
                single = "false"
            if expert == None:
                expert = "false"
            if trailing == None:
                trailing = "false"

            broker: MtBroker = (
                session.query(MtBroker).filter_by(id=brokerId, isDefault=True).first()
            )
            auth = HTTPBasicAuth(broker.login, encrypt.decode_base64(broker.password))

            url = f"{self.mt_url}/users?enableAccount=True"
            body = {
                "login": int(login),
                "all": all,
                "single": single,
                "expert": expert,
                "trailing": trailing,
            }
            headers = {"Content-Type": "application/json", "BrokerSever": broker.server}
            response = requests.patch(url, auth=auth, json=body, headers=headers)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"error with message reason: {response.reason}.")
            return {"login": 0}
        except Exception as e:
            session.rollback()
            print(f"Error enabling Mt account through service: {e}")
        finally:
            self.cn.closeSession(session)

    def getDealsbyLogin(self, login: str, from_date: str, to_date: str, brokerId: str):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            broker: MtBroker = (
                session.query(MtBroker).filter_by(id=brokerId, isDefault=True).first()
            )
            session.close()
            auth = HTTPBasicAuth(broker.login, encrypt.decode_base64(broker.password))

            url = (
                f"{self.mt_url}/metrics/journal?login={login}&from={from_date}&to={to_date}"
            )
            headers = {"Content-Type": "application/json", "BrokerSever": broker.server}
            response = requests.get(url, auth=auth, headers=headers)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"error with message reason: {response.reason}.")
            return {"login": 0}
        except Exception as e:
            session.rollback()
            print(f"Error getting deals by login for Mt account through service: {e}")
        finally:
            self.cn.closeSession(session)

    def getGroups(self, brokerId: str, platform: str):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            metaquotesfour = False
            metaquotes = False
            ctrader = False
            dxtrader = False

            if platform == "MT4":
                metaquotesfour = True
            if platform == "MT5":
                metaquotes = True
            if platform == "CTrader":
                ctrader = True
            if platform == "DxTrader":
                dxtrader = True

            broker: MtBrokerCon = (
                session.query(MtBrokerCon).filter(MtBrokerCon.mtBrokerId == brokerId).first()
            )
            auth = HTTPBasicAuth(broker.login, encrypt.decode_base64(broker.password))

            url = f"{self.mt_url}/groups"
            headers = {"Content-Type": "application/json", "BrokerSever": broker.server}
            response = requests.get(url, auth=auth, headers=headers)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"error with message reason: {response.reason}.")
            return {"login": 0}
        except Exception as e:
            session.rollback()
            print(f"Error getting Mt groups through service: {e}")
        finally:
            self.cn.closeSession(session)
