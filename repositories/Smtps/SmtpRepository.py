from handlers.Encrypt import EncryptUtil
from model.Smtps.smtpConfig import SmtpConfig
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
from repositories.Smtps.ISmtpRepository import ISmtpRepository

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
        "smtpName": obj.smtpName,
        "login": obj.login,
        "port": obj.port,
        "password": obj.password,
        "server": obj.server,
        "isDefault":obj.isDefault,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


class SmtpRepository(ISmtpRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createSmtp(self, smtp: SmtpConfig):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            smtp.password = encrypt.encode_base64(smtp.password)
            if(smtp.isDefault==True):
                session.query(SmtpConfig).update({"isDefault": False})
                session.commit()

            session.add(smtp)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating smtp: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateSmtp(self, smtp: SmtpConfig):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            old_smtp = session.query(SmtpConfig).filter_by(id=smtp.id).first()

            old_smtp.isDefault = smtp.isDefault
            old_smtp.login = smtp.login

            if old_smtp.password!= smtp.password:
                old_smtp.password = encrypt.encode_base64(smtp.password)
            
            old_smtp.server = smtp.server
            old_smtp.smtpName = smtp.smtpName
            old_smtp.updatedBy = smtp.updatedBy
            old_smtp.updatedAt = func.now()
            old_smtp.isActive = smtp.isActive

            if(smtp.isDefault==True):
                session.query(SmtpConfig).update({"isDefault": False})
                session.commit()
                return True

            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating smtp: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteSmtps(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(SmtpConfig).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting smtp: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getSmtpbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(SmtpConfig).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
        
    def getSmtpbyDefault(self):
        session = self.cn.getSession()
        try:
            result = session.query(SmtpConfig).filter_by(isDefault=True).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getSmtps(self):
        session = self.cn.getSession()
        try:
            list = session.query(SmtpConfig).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
