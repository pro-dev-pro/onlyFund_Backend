from model.Permissions.permissions import Permissions

import json

from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from repositories.Permissions.IPermissionsRepository import IPermissionsRepository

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
    return {"id": obj.id, "permision_name": obj.permision_name, "createdBy": obj.createdBy, "updatedBy": obj.updatedBy, "createdAt": obj.createdAt.strftime("%Y-%m-%d"), "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"), "isActive": obj.isActive}

class PermissionsRepository(IPermissionsRepository):

    def __init__(self):
        self.cn = ConnectionDB()
    
    def createPermission(self, permission: Permissions):
        session = self.cn.getSession()
        try:
            session.add(permission)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating permission: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def updatePermission(self, permission: Permissions):
        session = self.cn.getSession()
        try:
            old_permission = session.query(Permissions).filter_by(id=permission.id).first()
            old_permission.permision_name = permission.permision_name
            old_permission.rolId = permission.rolId
            old_permission.updatedBy = permission.updatedBy
            old_permission.updatedAt = func.now()
            old_permission.isActive = permission.isActive
            session.commit()
            return permission
        finally:
            self.cn.closeSession()
    
    def deletePermissions(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Permissions).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting permission: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPermissionsbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Permissions).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPermissionss(self):
        session = self.cn.getSession()
        try:
            list = session.query(Permissions).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
            