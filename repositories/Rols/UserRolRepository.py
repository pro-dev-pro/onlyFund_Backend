import json

from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from model.Rols.userRols import UserRols
from repositories.Rols.IUserRolRepository import IUserRolRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35  
# engine.pool_preheat = True
# engine.pool_timeout = 300 

# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session(expire_on_commit=False)

def userRol_list_json(obj):
    return {'id': obj.id, 'userId': obj.userId, 'rolId': obj.rolId,  'createdBy': obj.createdBy, 'updatedBy': obj.updatedBy, 'createdAt': obj.createdAt.strftime("%Y-%m-%d"), 'updatedAt': obj.updatedAt.strftime("%Y-%m-%d"), 'isActive': obj.isActive}

class UserRolRepository(IUserRolRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createUserRol(self, userRol: UserRols):
        session = self.cn.getSession()
        try:
            session.add(userRol)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating user rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateUserRol(self, userRol: UserRols):
        session = self.cn.getSession()
        try:
            old_userRol = session.query(UserRols).filter_by(id=userRol.id).first()
            old_userRol.userRol_name = userRol.userRol_name
            old_userRol.updatedBy = userRol.updatedBy
            old_userRol.updatedAt = func.now()
            old_userRol.isActive = userRol.isActive
            session.commit()
            return old_userRol
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteUserRol(self, id: str):
        session = self.cn.getSession()
        try:
            userRol = session.query(UserRols).filter_by(id=id).first()
            session.delete(userRol)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting user rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUserRolbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(UserRols).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUserRol(self):
        session = self.cn.getSession()
        try:
            list = session.query(UserRols).all()
            json_array_string = json.dumps(
                [userRol_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
