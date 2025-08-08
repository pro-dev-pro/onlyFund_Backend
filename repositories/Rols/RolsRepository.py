import json

from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
from model.Rols.userRols import UserRols

from repositories.Rols.IRolsRepository import IRolsRepository
from model.Rols.rols import Rols

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35  
# engine.pool_preheat = True
# engine.pool_timeout = 300 

# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session(expire_on_commit=False)

def rol_list_json(obj):
    return {
        "id": obj.id,
        "rol_name": obj.rol_name,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


class RolsRepository(IRolsRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createRol(self, rol: Rols):
        session = self.cn.getSession()
        try:
            session.add(rol)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateRol(self, rol: Rols):
        session = self.cn.getSession()
        try:
            old_rol = session.query(Rols).filter_by(id=rol.id).first()
            old_rol.rol_name = rol.rol_name
            old_rol.updatedBy = rol.updatedBy
            old_rol.updatedAt = func.now()
            old_rol.isActive = rol.isActive
            session.commit()
            return old_rol
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateUserRol(self, userId: str, newRolId):
        session = self.cn.getSession()
        try:
            old_UserRols = session.query(UserRols).filter_by(userId=userId).first()
            old_UserRols.rolId = newRolId
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error updating user rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def createUserRol(self, userId: str, newRolId):
        session = self.cn.getSession()
        try:
            userRols = UserRols()
            userRols.createdBy = "system"
            userRols.updatedBy = "system"
            userRols.createdAt = func.now()
            userRols.updatedAt = func.now()
            userRols.isActive = True
            userRols.rolId = newRolId
            userRols.userId = userId
            session.add(userRols)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating user rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteRol(self, id: str):
        session = self.cn.getSession()
        try:
            rol = session.query(Rols).filter_by(id=id).first()
            session.delete(rol)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getRolbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Rols).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating user rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getRolbyUserId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(UserRols).filter_by(userId=id).first()
            rol = session.query(Rols).filter_by(id=result.rolId).first()
            return rol
        except Exception as e:
            session.rollback()
            print(f"Error creating user rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getRolbyName(self, name: str):
        session = self.cn.getSession()
        try:
            result = session.query(Rols).filter_by(rol_name=name).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating user rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    

    def getRol(self):
        session = self.cn.getSession()
        try:
            list = session.query(Rols).all()
            json_array_string = json.dumps([rol_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating user rol: {e}")
            return False
        finally:
            self.cn.closeSession(session)
