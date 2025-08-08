from model.Affiliates.TierGroups import TierGroups
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from repositories.Affiliates.ITierGroupRepository import ITierGroupRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()




def to_list_json(obj):
    return {
        "id": obj.id,
        "name": obj.name,
        "percentage": str(obj.percentage),
        "userAttach": obj.userAttach,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


class TierGroupRepository(ITierGroupRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createTierGroup(self, tiergroups: TierGroups):
        session = self.cn.getSession()
        try:
            session.add(tiergroups)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating tier group: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateTierGroup(self, tiergroups: TierGroups):
        session = self.cn.getSession()
        try:
            old_tiergroups = (
                session.query(TierGroups).filter_by(id=tiergroups.id).first()
            )
            old_tiergroups.name = tiergroups.name
            old_tiergroups.percentage = tiergroups.percentage
            old_tiergroups.updatedBy = tiergroups.updatedBy
            old_tiergroups.updatedAt = func.now()
            old_tiergroups.isActive = tiergroups.isActive
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error updating tier group: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def disableTierGroup(self, id: str):
        session = self.cn.getSession()
        try:
            old_tiergroups = session.query(TierGroups).filter_by(id=id).first()

            old_tiergroups.updatedBy = old_tiergroups.updatedBy
            old_tiergroups.updatedAt = func.now()
            old_tiergroups.isActive = False
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error disabling tier group: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteTierGroup(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(TierGroups).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting tier group: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTierGroupbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(TierGroups).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTierGroupbyUsername(self, name: str):
        session = self.cn.getSession()
        try:
            result = session.query(TierGroups).filter_by(name=name).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTierGroupbyUserAttach(self, userId: str):
        session = self.cn.getSession()
        try:
            result = session.query(TierGroups).filter_by(userAttach=userId).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTierGroups(self):
        session = self.cn.getSession()
        try:
            list = session.query(TierGroups).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
