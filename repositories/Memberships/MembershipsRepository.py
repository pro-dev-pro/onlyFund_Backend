import datetime
from model.Memberships.memberships import Memberships
from repositories.Memberships.IMembershipsRepository import IMembershipsRepository
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
import json

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


def to_list_json(obj):
    return {
        "id": obj.id,
        "name": obj.name,
        "description": obj.description,
        "features": obj.features,
        "asAddons": obj.asAddons,
        "isPublic": obj.isPublic,
        "asVerification": obj.asVerification,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "membershipTypeId": obj.membershipTypeId,
        "isActive": obj.isActive,
    }


class MembershipsRepository(IMembershipsRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createMembership(self, membership: Memberships):
        session = self.cn.getSession()
        try:
            session.add(membership)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating membership: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateMembership(self, membership: Memberships):
        session = self.cn.getSession()
        try:
            old_membership = (
                session.query(Memberships).filter_by(id=membership.id).first()
            )
            old_membership.name = membership.name
            old_membership.description = membership.description
            old_membership.features = membership.features
            old_membership.isPublic = membership.isPublic
            old_membership.asVerification = membership.asVerification
            old_membership.updatedBy = membership.updatedBy
            old_membership.updatedAt = func.now()
            old_membership.isActive = membership.isActive
            session.commit()
            return old_membership
        except Exception as e:
            session.rollback()
            print(f"Error creating membership: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteMemberships(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Memberships).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting membership: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMembershipbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Memberships).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating membership: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def getMembershipbyType(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Memberships).filter(Memberships.membershipTypeId==id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating membership: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMembershipbyName(self, name: str):
        session = self.cn.getSession()
        try:
            result = session.query(Memberships).filter_by(name=name).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating membership: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMemberships(self):
        session = self.cn.getSession()
        try:
            list = session.query(Memberships).filter(Memberships.isActive == True).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating membership: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMembershipsFiltered(self, fromdate: datetime, todate: datetime):
        session = self.cn.getSession()
        try:
            list = (
                session.query(Memberships)
                .filter(Memberships.updatedAt.between(fromdate, todate))
                .all()
            )
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error updating coupn: {e}")
            return False
        finally:
            self.cn.closeSession(session)
