from model.CerticatesTemplates.challengeCerficate import ChallengeCerficate
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
from repositories.CertificateTemplate.IChallengeCerficateRepository import IChallengeCerficateRepository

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
        "certName": obj.certName,
        "isDefault":obj.isDefault,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }

class ChallengeCerficateRepository(IChallengeCerficateRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createChallengeCerficate(self, challengeCerficate: ChallengeCerficate):
        session = self.cn.getSession()
        try:
            session.add(challengeCerficate)
            session.commit()
            result = session.query(ChallengeCerficate).filter_by(certName=challengeCerficate.certName).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateChallengeCerficate(self, challengeCerficate: ChallengeCerficate):
        session = self.cn.getSession()
        try:
            old_challengeCerficate = session.query(ChallengeCerficate).filter_by(id=challengeCerficate.id).first()
            
            old_challengeCerficate.certName = challengeCerficate.certName
            old_challengeCerficate.template = challengeCerficate.template
            old_challengeCerficate.isDefault = challengeCerficate.isDefault
            
            old_challengeCerficate.updatedBy = challengeCerficate.updatedBy
            old_challengeCerficate.updatedAt = func.now()
            old_challengeCerficate.isActive = challengeCerficate.isActive
            session.commit()
            return challengeCerficate.id
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteChallengeCerficates(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(ChallengeCerficate).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting Challenge: {e}")
            return False
        finally:
            self.cn.closeSession(session)   

    def getChallengeCerficatebyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(ChallengeCerficate).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def getChallengeCerficatebyName(self, name: str):
        session = self.cn.getSession()
        try:
            result = session.query(ChallengeCerficate).filter_by(certName=name).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getChallengeCerficates(self):
        session = self.cn.getSession()
        try:
            list = session.query(ChallengeCerficate).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
