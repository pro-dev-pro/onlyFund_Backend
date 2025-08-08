from handlers.Encrypt import EncryptUtil
from model.Setting.setting import Settings
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
from repositories.Setting.ISettingRepository import ISettingRepository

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
        "module": obj.module,
        "property": obj.property,
        "value": obj.value,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }

class SettingRepository(ISettingRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createSetting(self, setting: Settings):
        session = self.cn.getSession()
        try:
            session.add(setting)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating setting: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateSetting(self, setting: Settings):
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            old_setting = session.query(Settings).filter_by(id=setting.id).first()

            old_setting.module = setting.module
            old_setting.property = setting.property
            old_setting.value = setting.value

            old_setting.updatedBy = setting.updatedBy
            old_setting.updatedAt = func.now()
            old_setting.isActive = setting.isActive
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating updating setting: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteSetting(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Settings).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting setting: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getSettingbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Settings).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getSettingbyModule(self, module: str):
        session = self.cn.getSession()
        try:
            result = session.query(Settings).filter_by(module=module).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getSettings(self):
        session = self.cn.getSession()
        try:
            list = session.query(Settings).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getSettingsbyProperty(self, prop: str):
        session = self.cn.getSession()
        try:
            result = session.query(Settings).filter_by(property=prop).first()
            return json.loads(json.dumps({f"{prop}": result.value}))
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
