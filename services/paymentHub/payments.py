import json
from dotenv import load_dotenv
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
import os
import sys
from entities.CrypyoChill.Invoice import Invoice
from entities.CrypyoChill.Payload import Payload
from helpers.connectionDB import ConnectionDB
from model.PaymentMethods.paymentMethod import PaymentMethod
from repositories.PaymentMethod.PaymentMethodRepository import PaymentMethodRepository
from services.cryptochill.cryptop import Crypto

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

class Payments:

    def __init__(self):
        self.cn = ConnectionDB()

    def make_payment(self,  payload: any):
        session = self.cn.getSession()
        try:
            result = (
                session.query(PaymentMethod)
                .filter(PaymentMethod.type == "crypto", PaymentMethod.isDefault)
                .first()
            )
            session.close()
            crypto = Crypto(result.server, result.key, result.secret)
            if result.isDefault == True:
                return crypto.create_invoice(payload)
        except Exception as e:
            session.rollback()
            print(f"Error creating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getInvoice(self, invoiceId: str):
        session = self.cn.getSession()
        try:
            result = (
                session.query(PaymentMethod)
                .filter(PaymentMethod.type == "crypto", PaymentMethod.isDefault)
                .first()
            )
            session.close()
            crypto = Crypto(result.server, result.key, result.secret)
            if result.isDefault == True:
                return crypto.getInvoiceInfo(invoiceId)
        except Exception as e:
            session.rollback()
            print(f"Error creating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getInvoiceQr(self, invoiceId: str):
        session = self.cn.getSession()
        try:
            result = (
                session.query(PaymentMethod)
                .filter(PaymentMethod.type == "crypto", PaymentMethod.isDefault)
                .first()
            )
            session.close()
            crypto = Crypto(result.server, result.key, result.secret)
            if result.isDefault == True:
                return crypto.getQrInvoice(invoiceId)
        except Exception as e:
            session.rollback()
            print(f"Error creating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def aprove_payment(self, id: str):
        session = self.cn.getSession()
        try:
            crypto = Crypto()
            result = (
                session.query(PaymentMethod)
                .filter(PaymentMethod.type == "crypto", PaymentMethod.isDefault)
                .first()
            )
            session.close()
        except Exception as e:
            session.rollback()
            print(f"Error creating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getCoins(self):
        session = self.cn.getSession()
        try:
            result = (
                session.query(PaymentMethod)
                .filter(PaymentMethod.type == "crypto", PaymentMethod.isDefault)
                .first()
            )
            crypto = Crypto(result.server, result.key, result.secret)
            session.close()
            return crypto.getCoinList("548e48eb-6cca-4f0e-8108-8ea191d5c415")
        except Exception as e:
                session.rollback()
                print(f"Error creating coupon: {e}")
                return False
        finally:
            self.cn.closeSession(session)
