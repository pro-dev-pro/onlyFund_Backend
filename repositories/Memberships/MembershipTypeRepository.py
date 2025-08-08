from entities.PriceRates.PriceRateModel import PriceRateModel
from model.PriceRates.priceRates import PriceRates
from entities.Memberships.MembershipTypeModel import MembershipTypeModel
from model.Memberships.membershipType import MembershipType
import json

from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from repositories.Memberships.IMembershipTypeRepository import IMembershipTypeRepository


sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


def to_list_json(obj):
    return {
        "id": obj.id,
        "type": obj.type,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }

class MembershipTypeRepository(IMembershipTypeRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createMembershipType(self, membershipType: MembershipType):
        session = self.cn.getSession()
        try:
            session.add(membershipType)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating membership type: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateMembershipType(self, membershipType: MembershipType):
        session = self.cn.getSession()
        try:
            old_membershipType = (
                session.query(MembershipType).filter_by(id=membershipType.id).first()
            )
            old_membershipType.type = membershipType.type
            old_membershipType.updatedBy = membershipType.updatedBy
            old_membershipType.updatedAt = func.now()
            old_membershipType.isActive = membershipType.isActive
            session.commit()
            return old_membershipType
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteMembershipTypes(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(MembershipType).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting membership type: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMembershipTypebyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(MembershipType).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMembershipTypebyType(self, type: str):
        session = self.cn.getSession()
        try:
            result = session.query(MembershipType).filter_by(type=type).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMembershipTypewithRates(self, sort: bool = False):
        session = self.cn.getSession()
        try:
            if sort is not None:
                typesList = (
                    session.query(MembershipType)
                    .filter(MembershipType.isActive != False)
                    .order_by(MembershipType.type)
                    .all()
                )
            else:
                typesList = (
                    session.query(MembershipType)
                    .filter(MembershipType.isActive != False)
                    .all()
                )
            typeswithrates = []

            for t in typesList:
                priceRates = []
                membershipTypeModel = MembershipTypeModel()
                membershipTypeModel.id = t.id
                membershipTypeModel.type = t.type
                membershipTypeModel.isActive = t.isActive

                ratesList = session.query(PriceRates).filter_by(membershipTypeId=t.id).all()
                for rate in ratesList:
                    priceRateModel = PriceRateModel()
                    priceRateModel.id = rate.id
                    priceRateModel.account_size = rate.account_size
                    priceRateModel.price = rate.price
                    priceRateModel.isActive = rate.isActive
                    priceRates.insert(len(priceRates), priceRateModel.__json__())
                membershipTypeModel.priceRates = priceRates
                typeswithrates.insert(len(typeswithrates), membershipTypeModel.__json__())
            return typeswithrates
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMembershipTypes(self):
        session = self.cn.getSession()
        try:
            list = (
                session.query(MembershipType).filter(MembershipType.isActive == True).all()
            )
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
