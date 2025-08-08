from model.Orders.addons import Addons
import json
from dotenv import load_dotenv
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from helpers.connectionDB import ConnectionDB
import os
import sys
from repositories.Orders.IAddonsRepository import IAddonsRepository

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
        "name": obj.name,
        "description": obj.description,
        "priceType": obj.priceType,
        "priceRateId": obj.priceRateId,
        "amount": str(obj.amount),
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }

class AddonsRepository(IAddonsRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createAddon(self, addon: Addons):
        session = self.cn.getSession()
        try:
            session.add(addon)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating addon: {e}")
            return False
        finally:
            session.cn.closeSession(session)

    def updateAddon(self, addon: Addons):
        session = self.cn.getSession()
        try:
            old_addon = session.query(Addons).filter_by(id=addon.id).first()
            old_addon.name = addon.name
            old_addon.description = addon.description
            old_addon.amount = addon.amount
            old_addon.priceType = addon.priceType
            old_addon.priceRateId= addon.priceRateId

            old_addon.updatedBy = addon.updatedBy
            old_addon.updatedAt = func.now()
            old_addon.isActive = addon.isActive
            session.commit()
            return old_addon
        except Exception as e:
            session.rollback()
            print(f"Error updating addon: {e}")
            return None
        finally:
            self.cn.closeSession(session)

    def deleteAddons(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Addons).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting addon: {e}")
            return False
        finally:
            session.closeSession(session)

    def getAddonById(self, id: str):
        session = self.getSession()
        try:
            result = session.query(Addons).filter_by(id=id).first()
            return result
        finally:
            session.closeSession(session)

    def getAddons(self):
        session = self.cn.getSession()
        try:
            list = session.query(Addons).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        finally:
            self.cn.closeSession(session)
