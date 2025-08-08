import json
import random
from dotenv import load_dotenv
from handlers.Encrypt import EncryptUtil
import os
import sys
import requests
from requests.auth import HTTPBasicAuth
from helpers.connectionDB import ConnectionDB

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

USERNAME_DXT = "api_envicrm"
PASSWORD_DXT = "p8aarageinvjh6qkcq5jpo76ao"
DOMAIN_DXT = "default"

class DxTradeApiService:
    def __init__(self):
        self.cn = ConnectionDB()

    def getDxtSessionToken(self):
        session = self.cn.getSession()
        try:
            url = "https://beta.dx.trade/dxweb/rest/login"
            headers = {"Content-Type": "application/json"}
            body = {
                "username": USERNAME_DXT,
                "domain": DOMAIN_DXT,
                "password": PASSWORD_DXT
            }
            response = requests.post(url, json=body, headers=headers)
            if response.status_code == 200:
                sessionToken = response.json().get("sessionToken")
                return sessionToken
            else:
                print(f"Error getting session token: {response.reason}.")
                return None
        except Exception as e:
            print(f"Error getting session token through service: {e}")
        finally:
            self.cn.closeSession(session)

    def registerDxtUser(self):
        session = self.cn.getSession()
        try:
            sessionToken = self.getDxtSessionToken()
            url = "https://beta.dx.trade/dxweb/rest/api/register/client"
            headers = {
                    "Content-Type": "application/json",
                    "Authorization": "Bearer " + sessionToken
                    }
            body = {
                    "domain": "default",
                    "login": "ASDRFASDRSA3",
                    "accounts": [
                        {
                        "clearingCode": "default",
                        "accountCode": "JDASF87J9DFA",
                        "brokerCode": "root_broker",
                        "type": "CLIENT",
                        "status": "FULL_TRADING",
                        "accountCashType": "MARGIN",
                        "expirationDate": "2024-08-07T12:00:00.000Z",
                        "accountType": "DEMO",
                        "currency": "USD",
                        "balance": 5000,
                        "credit": 0
                        }
                    ],
                    "fullName": "NameOjahns",
                    "email": "asfdfds",
                    "brokerCode": "root_broker",
                    "type": "CLIENT",
                    "status": "ONLINE",
                    "password": "9A7SHFDA"
            }
                    # "groups": [
                    #     "CPG-root@default"
                    # ]
            response = requests.post(url, json=body, headers=headers)
            if response.status_code == 200:
                return response.text
            else:
                print(f"Error registering DxTrade User: {response.reason}.")
                return None
        except Exception as e:
            print(f"Error registering DxTrade user through service: {e}")
        finally:
            self.cn.closeSession(session)

    def registerDxtAccount(self, user, accountData):
        session = self.cn.getSession()
        try:
            sessionToken = self.getDxtSessionToken()
            url = f"https://beta.dx.trade/dxweb/rest/api/register/client/default/{user}/account"
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {sessionToken}"
            }

            accountCode = self.generateAccountCode()
            expirationDate = accountData.get("expiration")

            body = {
                "clearingCode": "default",
                "accountCode": accountCode,
                "brokerCode": "root_broker",
                "type": "CLIENT",
                "status": "FULL_TRADING",
                "accountCashType": "MARGIN",
                "expirationDate": expirationDate,
                "accountType": "DEMO",
                "currency": "USD",
                "balance": 5000,
                "credit": 0
            }

            response = requests.post(url, json=body, headers=headers)
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Error registering client account: {response.reason}.")
                return None
        except Exception as e:
            print(f"Error registering client account through service: {e}")
            return None
        finally:
            self.cn.closeSession(session)

    def getDxtUser(self, login: str):
        session = self.cn.getSession()
        try:
            sessionToken = self.getDxtSessionToken()
            url = f"https://beta.dx.trade/dxweb/rest/api/register/client/default/{login}"
            headers = {
                    "Content-Type": "application/json",
                    "Authorization": "Bearer " + sessionToken
                    }
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                return response.text
            else:
                print(f"Error getting DxTrade user: {response.reason}.")
                return None
        except Exception as e:
            session.rollback()
            print(f"Error getting DxTrade user through service: {e}")
        finally:
            self.cn.closeSession(session)

    def getDxtAccount(self, accountCode: str):
        session = self.cn.getSession()
        try:
            sessionToken = self.getDxtSessionToken()
            url = f"https://beta.dx.trade/dxweb/rest/api/register/account/default/{accountCode}"
            headers = {
                    "Content-Type": "application/json",
                    "Authorization": "Bearer " + sessionToken
                    }
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                return response.text
            else:
                print(f"Error getting DxTrade account: {response.reason}.")
                return None
        except Exception as e:
            session.rollback()
            print(f"Error getting DxTrade account through service: {e}")
        finally:
            self.cn.closeSession(session)

    def updateDxtAccount(self, accountCode: str, status: str = None, expirationDate: int = None, credit: float = None, metadata: dict = None):
        session = self.cn.getSession()
        try:
            sessionToken = self.getDxtSessionToken()
            url = f"https://beta.dx.trade/dxweb/rest/api/register/account/default/{accountCode}"
            headers = {
                    "Content-Type": "application/json",
                    "Authorization": "Bearer " + sessionToken
                    }
            body = {}
            if status is not None:
                body["status"] = status
            if expirationDate is not None:
                body["expirationDate"] = expirationDate
            if credit is not None:
                body["credit"] = credit
            if metadata is not None:
                body["metadata"] = metadata

            response = requests.put(url, json=body, headers=headers)
            if response.status_code == 200:
                return response.text
            else:
                print(f"Error updating account: {response.reason}.")
                return None
        except Exception as e:
            print(f"Error updating account through service: {e}")
        finally:
            self.cn.closeSession(session)

    def getDxtAccountMetrics(self, accountCode: str):
        session = self.cn.getSession()
        try:
            sessionToken = self.getDxtSessionToken()
            url = f"https://beta.dx.trade/dxsca-web/accounts/default:{accountCode}/metrics?include-positions=true"
            headers = {
                    "Content-Type": "application/json",
                    "Authorization": "DXAPI " + sessionToken
                    }
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                return json.loads(response.text)
            else:
                print(f"Error getting account metrics: {response.reason}.")
                return None
        except Exception as e:
            print(f"Error getting account metrics through service: {e}")
        finally:
            self.cn.closeSession(session)

    def getDxtAccountOrders(self, accountCode: str):
        session = self.cn.getSession()
        try:
            sessionToken = self.getDxtSessionToken()
            url = f"https://beta.dx.trade/dxsca-web/accounts/default:{accountCode}/orders/history"
            headers = {
                    "Content-Type": "application/json",
                    "Authorization": "DXAPI " + sessionToken
                    }
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                return json.loads(response.text)
            else:
                print(f"Error getting account orders: {response.reason}.")
                return None
        except Exception as e:
            print(f"Error getting account orders through service: {e}")
        finally:
            self.cn.closeSession(session)

    def getInstrument(self, symbol: str):
        session = self.cn.getSession()
        try:
            sessionToken = self.getDxtSessionToken()
            url = f"https://beta.dx.trade/dxsca-web/instruments/{symbol}"
            headers = {
                    "Content-Type": "application/json",
                    "Authorization": "DXAPI " + sessionToken
                    }
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                return response.text
            else:
                print(f"Error getting Dxt Instrument: {response.reason}.")
                return None
        except Exception as e:
            print(f"Error getting Dxt Instrument through service: {e}")
        finally:
            self.cn.closeSession(session)

    def generateAccountCode(length=10):
        string = ''
        characters = string.ascii_uppercase + string.digits
        account_code = ''.join(random.choice(characters) for _ in range(length))
        return account_code