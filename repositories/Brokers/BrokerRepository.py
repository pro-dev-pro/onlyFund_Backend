from handlers.Encrypt import EncryptUtil
from model.Brokers.mtBroker import MtBroker
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
from repositories.Brokers.IBrokerRepository import IBrokerRepository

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
        "platformName": obj.platformName,
        "brokerName": obj.brokerName,
        "asMetaquotesfour": obj.asMetaquotesfour,
        "asMetaquotes": obj.asMetaquotes,
        "asDxtrader": obj.asDxtrader,
        "asCtrader": obj.asCtrader,
        "login": obj.login,
        "password": obj.password,
        "server": obj.server,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt,
        "updatedAt": obj.updatedAt,
        "isDefault": obj.isDefault,
        "isActive": obj.isActive,
    }


class BrokerRepository(IBrokerRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createBroker(self, broker: MtBroker):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            broker.password = encrypt.encode_base64(broker.password)
            if broker.asMetaquotes == True:
                broker.platformName = "metaquotes"
            if broker.asDxtrader == True:
                broker.platformName = "dxtrader"
            if broker.asCtrader == True:
                broker.platformName = "ctrader"

            session.add(broker)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print("Error creating broker: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateBroker(self, broker: MtBroker):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            old_broker = session.query(MtBroker).filter_by(id=broker.id).first()
            
            old_broker.isDefault = broker.isDefault
            old_broker.login = broker.login
            if old_broker.password != broker.password:
                old_broker.password = encrypt.encode_base64(broker.password)

            old_broker.server = broker.server
            old_broker.brokerName = broker.brokerName
            old_broker.updatedBy = broker.updatedBy
            
            old_broker.updatedAt = func.now()
            old_broker.isActive = broker.isActive
            session.commit()
            return old_broker
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteBrokers(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(MtBroker).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting broker: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getBrokerbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(MtBroker).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getBrokerbyIdDefault(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(MtBroker).filter(MtBroker.id==id, MtBroker.isDefault==1).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getBrokerDefault(self):
        session = self.cn.getSession()
        try:
            result = session.query(MtBroker).filter(MtBroker.isDefault==1).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getBrokers(self):
        session = self.cn.getSession()
        try:
            list = session.query(MtBroker).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
