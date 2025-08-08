from entities.Certificates.Certificate import CerficateModel
from model.Users.users import Users
from model.Certicates.Cerficate import Cerficate
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
from repositories.Certificates.ICerficateRepository import ICerficateRepository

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
        "name": obj.name,
        "certificateType": obj.certificateType,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt,
        "updatedAt": obj.updatedAt,
        "userId": obj.userId,
        "isActive": obj.isActive,
    }

class CerficateRepository(ICerficateRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createCerficate(self, cerficate: Cerficate):
        session = self.cn.getSession()
        try:
            session.add(cerficate)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating certificate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateCerficate(self, cerficate: Cerficate):
        session = self.cn.getSession()
        try:
            old_cerficate = session.query(Cerficate).filter_by(id=cerficate.id).first()

            old_cerficate.certName = cerficate.certName
            old_cerficate.certificateType = cerficate.certificateType
            old_cerficate.certificateFile = cerficate.certificateFile
            old_cerficate.updatedBy = cerficate.updatedBy
            old_cerficate.updatedAt = func.now()
            old_cerficate.isActive = cerficate.isActive
            session.commit()
            return old_cerficate
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteCerficates(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Cerficate).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting certificates: {e}")
            return False
        finally:
            self.cn.closeSession(session)


    def getCerficatebyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Cerficate).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getCerficatebyName(self, name: str):
        session = self.cn.getSession()
        try:
            result = session.query(Cerficate).filter_by(certName=name).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getCerficates(self):
        session = self.cn.getSession()
        try:
            list = session.query(Cerficate).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getCerficatebyUserName(self, username: str):
        session = self.cn.getSession()
        try:
            users = session.query(Users).filter_by(username=username).first()
            list = session.query(Cerficate).filter_by(userId=users.id).all()

            certList = []
            for cert in list:
                o = cert.__json__()
                o["name"] = users.given_name + " " + users.family_name
                cerficateModel= CerficateModel(**o)
                certList.append(cerficateModel)

            json_array_string = json.dumps([to_list_json(obj) for obj in certList])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
