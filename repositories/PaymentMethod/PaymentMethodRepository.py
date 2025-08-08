from model.PaymentMethods.paymentMethod import PaymentMethod
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
from handlers.Encrypt import EncryptUtil
from repositories.PaymentMethod.IPaymentMethodRepository import IPaymentMethodRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35  
# engine.pool_preheat = True
# engine.pool_timeout = 300 

# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session(expire_on_commit=False)

def to_list_json(obj):
    return {
        "id": obj.id,
        "paymentName": obj.paymentName,
        "login": obj.login,
        "password": obj.password,
        "server": obj.server,
        "token": obj.token,
        "secret": obj.secret,
        "key": obj.key,
        "type": obj.type,
        "networkFee" : obj.networkFee,
        "isDefault": obj.isDefault,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }

class PaymentMethodRepository(IPaymentMethodRepository):

    def __init__(self):
        self.cn = ConnectionDB()
    
    def createPaymentMethod(self, paymentMethod: PaymentMethod):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            paymentMethod.password = encrypt.encode_base64(paymentMethod.password)
            session.add(paymentMethod)
            session.commit()
            return True
        except Exception as e:
            session.rollback
            print(f"Error creating payment method: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updatePaymentMethod(self, paymentMethod: PaymentMethod):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            old_paymentMethod = (
                session.query(PaymentMethod).filter_by(id=paymentMethod.id).first()
            )

            old_paymentMethod.login = paymentMethod.login
            if paymentMethod.password == None:
                paymentMethod.password=''
                
            old_paymentMethod.password = encrypt.encode_base64(paymentMethod.password)
            old_paymentMethod.server = paymentMethod.server
            old_paymentMethod.paymentName = paymentMethod.paymentName
            old_paymentMethod.token = paymentMethod.token
            old_paymentMethod.key = paymentMethod.key
            old_paymentMethod.secret = paymentMethod.secret
            old_paymentMethod.networkFee = paymentMethod.networkFee

            old_paymentMethod.isDefault = paymentMethod.isDefault
            old_paymentMethod.updatedBy = paymentMethod.updatedBy
            old_paymentMethod.updatedAt = func.now()
            old_paymentMethod.isActive = paymentMethod.isActive
            session.commit()
            return old_paymentMethod
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deletePaymentMethods(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(PaymentMethod).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting payment method: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPaymentMethodbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(PaymentMethod).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPaymentMethods(self):
        session = self.cn.getSession()
        try:
            list = session.query(PaymentMethod).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def getPaymentMethodDefaultCrypto(self):
        session = self.cn.getSession()
        try:
            result = session.query(PaymentMethod).filter_by(type='crypto', isDefault=True).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPaymentMethodDefaultFiat(self):
        session = self.cn.getSession()
        try:
            result = session.query(PaymentMethod).filter_by(type='fiat', isDefault=True).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
