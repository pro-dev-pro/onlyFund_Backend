from abc import ABC, abstractmethod
from model.Affiliates import UserUniLevel
from model.Affiliates.UserTier import UserTier
from model.Affiliates.Tier import Tier

import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from model.Affiliates.TierGroups import TierGroups
from model.Affiliates.UserMultiLevel import UserMultiLevel
from model.Users.users import Users
from repositories.Affiliates.ITierRepository import ITierRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


def to_list_json(obj):
    return {
        "id": obj.id,
        "name": obj.name,
        "percentage": str(obj.percentage),
        "minWithdrawalAmount": str(obj.minWithdrawalAmount),
        "withdrawalDay": str(obj.withdrawalDay),
        "minOrder": str(obj.minOrder),
        "maxOrder": str(obj.maxOrder),
        "tierType": str(obj.tierType),
        "minAmount": str(obj.minAmount),
        "maxAmount": str(obj.maxAmount),
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


def to_tier_json(obj):
    return {
        "id": obj.id,
        "name": obj.name,
        "percentage": str(obj.percentage),
        "minOrder": str(obj.minOrder),
        "maxOrder": str(obj.maxOrder),
        "tierType": str(obj.tierType),
        "minAmount": str(obj.minAmount),
        "maxAmount": str(obj.maxAmount),
        "isActive": obj.isActive,
    }


def to_tier_json(obj):
    return {
        "id": obj.id,
        "group": obj.group,
        "name": obj.name,
        "tiers": obj.tiers,
        "type": obj.type,
        "percentage": str(obj.percentage),
        "isActive": obj.isActive,
    }


def to_tier_json(obj):
    return {
        "id": obj.id,
        "group": obj.group,
        "name": obj.name,
        "tiers": obj.tiers,
        "type": obj.type,
        "percentage": str(obj.percentage),
        "isActive": obj.isActive,
    }


class TierRepository(ITierRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createTier(self, tier: Tier):
        session = self.cn.getSession()
        try:
            session.add(tier)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateTier(self, tier: Tier):
        session = self.cn.getSession()
        try:
            old_tier = session.query(Tier).filter_by(id=tier.id).first()
            if old_tier is None:
                del tier.id
                session.add(tier)
                session.commit()
                session.close()
                return True

            old_tier.groupId = tier.groupId
            old_tier.percentage = tier.percentage
            old_tier.withdrawalDay = tier.withdrawalDay
            old_tier.minWithdrawalAmount = tier.minWithdrawalAmount

            old_tier.minAmount = tier.minAmount
            old_tier.maxAmount = tier.maxAmount
            old_tier.minOrder = tier.minOrder
            old_tier.maxOrder = tier.maxOrder
            old_tier.updatedBy = tier.updatedBy
            old_tier.updatedAt = func.now()
            old_tier.isActive = tier.isActive
            session.commit()
            session.close()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteTiers(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Tier).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTierbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Tier).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error deleting tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTierbyUsername(self, username: str):
        session = self.cn.getSession()
        try:
            result = session.query(Tier).filter_by(username=username).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error deleting tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    # def getTierbyUsername(self, id: str):

    #     tiers = []
    #     result = session.query(UserTier).filter(UserTier.userId == id).all()
    #     for tier in result:
    #         result = session.query(Tier).filter_by(id=tier.tierId).first()
    #         if result.tierType == 0:
    #             tiers.append(
    #                 {
    #                     "tier": result.name,
    #                     "orders": result.maxOrder,
    #                     "ts": result.amount,
    #                     ""
    #                 }
    #             )
    #         if result.tierType == 1:
    #             return ""

    #     session.close()
    #     return result

    def getTiers(self):
        session = self.cn.getSession()
        try:
            query = session.query(
                TierGroups.id.label("id"),
                TierGroups.name.label("group"),
                Tier.name.label("name"),
                Tier.tierType.label("type"),
                func.count(Tier.id).label("tiers"),
                func.sum(Tier.percentage).label("percentage"),
                TierGroups.isActive,
            )
            query = query.join(TierGroups, TierGroups.id == Tier.groupId)
            list = query = query.group_by(
                TierGroups.id,
                TierGroups.name,
                Tier.tierType,
                Tier.name,
                TierGroups.isActive,
            ).all()

            json_array_string = json.dumps([to_tier_json(obj) for obj in list])
            session.close()
            return json.loads(json_array_string)

        except Exception as e:
            session.rollback()
            print(f"Error deleting tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateUserConfirminS(self, name: str, group: str, userId: str):
        session = self.cn.getSession()
        try:
            user = session.query(Users).filter_by(id=userId).first()
            
            to_del = session.query(UserMultiLevel).filter(UserMultiLevel.userId==user.id).all()
            for d in to_del:
                session.delete(d)
                session.commit()
            to_del = session.query(UserUniLevel).filter(UserUniLevel.userId==user.id).all()
            for d in to_del:
                session.delete(d)
                session.commit()
            to_del = session.query(UserTier).filter(UserTier.userId==user.id).all()
            for d in to_del:
                session.delete(d)
                session.commit()
            
            multi = (
                session.query(Tier)
                .filter(Tier.groupId == group, Tier.name == name)
                .all()
            )
            for m in multi:
                obj = {
                    "tierId": m.id,
                    "userId": user.id,
                    "createdBy": "system",
                    "updatedBy": "system",
                }
                userTier = UserTier(**obj)

                session.add(userTier)
                session.commit()
            session.close()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUserTierConfig(self, userId: str):
        session = self.cn.getSession()
        try:
            userTiers = session.query(UserTier).filter(UserTier.userId == userId).all()
            tiers = []

            for tier in userTiers:
                tierType = (
                    session.query(Tier).filter(Tier.id == tier.tierId).first().tierType
                )
                break

            return {
                "tierType": tierType,
            }
        except Exception as e:
            session.rollback()
            print(f"Error deleting tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteTiersAll(self, group: str, name: str):
        session = self.cn.getSession()
        try:
            list = (
                session.query(Tier)
                .filter(Tier.name == name, Tier.groupId == group)
                .all()
            )
            for l in list:
                session.delete(l)
                session.commit()
            session.close()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTierbyGroupName(self, name: str, group: str):
        session = self.cn.getSession()
        try:
            list = (
                session.query(Tier)
                .filter(Tier.name == name, Tier.groupId == group)
                .order_by(Tier.name.asc())
                .all()
            )
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            item = session.query(TierGroups).filter_by(id=group).first()
            session.close()
            return json.loads(
                json.dumps(
                    {
                        "id": item.id,
                        "percentage": str(item.percentage),
                        "group": item.name,
                        "name": name,
                        "tier": json.loads(json_array_string),
                    }
                )
            )
        except Exception as e:
            session.rollback()
            print(f"Error deleting tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getComTierbyName(self, name: str):
        session = self.cn.getSession()
        try:
            list = (
                session.query(Tier)
                .filter(Tier.name == name)
                .order_by(Tier.tierType.asc())
                .all()
            )
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            session.close()
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error deleting tier: {e}")
            return False
        finally:
            self.cn.closeSession(session)
