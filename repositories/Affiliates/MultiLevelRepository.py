from abc import ABC, abstractmethod
from model.Affiliates.UserTier import UserTier
from model.Affiliates.UserUniLevel import UserUniLevel
from model.Affiliates.UserMultiLevel import UserMultiLevel
from model.Affiliates.MultiLevel import MultiLevel

import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from model.Affiliates.UniLevel import UniLevel
from model.Affiliates.TierGroups import TierGroups
from model.Users.users import Users
from repositories.Affiliates.IMultiLevelRepository import IMultiLevelRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35
# engine.pool_preheat = True
# engine.pool_timeout = 300


def to_uni_list_json(obj):
    return {
        "id": obj.id,
        "name": obj.name,
        "groupname": obj.groupname,
        "groupId": obj.groupId,
        "level": obj.level,
        "percentage": str(obj.percentage),
        "minWithdrawalAmount": str(obj.minWithdrawalAmount),
        "withdrawalDay": str(obj.withdrawalDay),
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


def to_list_json(obj):
    return {
        "id": obj.id,
        "name": obj.name,
        "groupId": obj.groupId,
        "level": obj.level,
        "percentage": str(obj.percentage),
        "minWithdrawalAmount": str(obj.minWithdrawalAmount),
        "withdrawalDay": str(obj.withdrawalDay),
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


def to_multi_json(obj):
    return {
        "id": obj.id,
        "group": obj.group,
        "name": obj.name,
        "level": obj.level,
        "percentage": str(obj.percentage),
        "isActive": obj.isActive,
    }


class MultiLevelRepository(IMultiLevelRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createMultiLevel(self, multiLevel: MultiLevel):
        session = self.cn.getSession()
        try:
            session.add(multiLevel)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating multilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateMultiLevel(self, multiLevel: MultiLevel):
        session = self.cn.getSession()
        try:
            old_multiLevel = (
                session.query(MultiLevel).filter_by(id=multiLevel.id).first()
            )
            if old_multiLevel is None:
                del multiLevel.id
                session.add(multiLevel)
                session.commit()
                session.close()
                return True

            old_multiLevel.groupId = multiLevel.groupId
            old_multiLevel.name = multiLevel.name
            old_multiLevel.level = multiLevel.level
            old_multiLevel.percentage = multiLevel.percentage
            old_multiLevel.minWithdrawalAmount = multiLevel.minWithdrawalAmount
            old_multiLevel.withdrawalDay = multiLevel.withdrawalDay

            old_multiLevel.updatedBy = multiLevel.updatedBy
            old_multiLevel.updatedAt = func.now()
            old_multiLevel.isActive = multiLevel.isActive
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error updating multilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteMultiLevels(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(MultiLevel).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting multilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteMultiLevelsAll(self, group: str, name: str):
        session = self.cn.getSession()
        try:
            list = (
                session.query(MultiLevel)
                .filter(MultiLevel.name == name, MultiLevel.groupId == group)
                .all()
            )
            for l in list:
                session.delete(l)
                session.commit()
            session.close()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting multilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMultiLevelbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(MultiLevel).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error deleting multilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMultiLevelbyUsername(self, username: str):
        session = self.cn.getSession()
        try:
            result = session.query(MultiLevel).filter_by(username=username).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error deleting multilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMultiLevels(self):
        session = self.cn.getSession()
        try:
        
            query = session.query(
                TierGroups.id.label("id"),
                MultiLevel.name.label("name"),
                TierGroups.name.label("group"),
                func.count(MultiLevel.id).label("level"),
                func.sum(MultiLevel.percentage).label("percentage"),
                TierGroups.isActive,
            )

            query = query.join(TierGroups, TierGroups.id == MultiLevel.groupId)
            list = query = query.group_by(
                TierGroups.id, TierGroups.name, MultiLevel.name, TierGroups.isActive
            ).all()

            json_array_string = json.dumps([to_multi_json(obj) for obj in list])
            session.close()
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error deleting multilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMultiLevelbyGroupName(self, group: str, name: str):
        session = self.cn.getSession()
        try:
            list = (
                session.query(MultiLevel)
                .filter(MultiLevel.name == name, MultiLevel.groupId == group)
                .order_by(MultiLevel.level.asc())
                .all()
            )
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            item = session.query(TierGroups).filter_by(id=group).first()

            return json.loads(
                json.dumps(
                    {
                        "id": item.id,
                        "percentage": str(item.percentage),
                        "group": item.name,
                        "name": name,
                        "multilevel": json.loads(json_array_string),
                    }
                )
            )
        except Exception as e:
            session.rollback()
            print(f"Error deleting multilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMultiLevelbyName(self, name: str):
        session = self.cn.getSession()
        try:
            list = (
                session.query(MultiLevel)
                .filter(MultiLevel.name == name)
                .order_by(MultiLevel.level.asc())
                .all()
            )
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            session.close()
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error deleting multilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUniLevelbyName(self, name: str):
        session = self.cn.getSession()
        try:
            list = (
                session.query(UniLevel)
                .filter(UniLevel.name == name)
                .order_by(UniLevel.level.asc())
                .all()
            )
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            session.close()
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error deleting multilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def createUniLevel(self, uniLevel: UniLevel):
        session = self.cn.getSession()
        try:
            session.add(uniLevel)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating unilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateUniLevel(self, uniLevel: UniLevel):
        session = self.cn.getSession()
        try:
            old_uniLevel = session.query(UniLevel).filter_by(id=uniLevel.id).first()

            old_uniLevel.groupId = uniLevel.groupId
            old_uniLevel.name = uniLevel.name
            old_uniLevel.level = uniLevel.level
            old_uniLevel.percentage = uniLevel.percentage
            old_uniLevel.minWithdrawalAmount = uniLevel.minWithdrawalAmount
            old_uniLevel.withdrawalDay = uniLevel.withdrawalDay

            old_uniLevel.updatedBy = uniLevel.updatedBy
            old_uniLevel.updatedAt = func.now()
            old_uniLevel.isActive = uniLevel.isActive
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error updating unilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteUniLevels(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(UniLevel).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting unilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUniLevelbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(UniLevel).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error deleting unilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUniLevelbyUsername(self, username: str):
        session = self.cn.getSession()
        try:
            result = session.query(UniLevel).filter_by(username=username).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error deleting unilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUniLevels(self):
        session = self.cn.getSession()
        try:
            list = session.query(UniLevel).all()
            groupName = []
            for item in list:
                group = session.query(TierGroups).filter_by(id=item.groupId).first()
                item.groupId = group.id
                item.groupname = group.name
                groupName.append(item)
            json_array_string = json.dumps([to_uni_list_json(obj) for obj in groupName])
            session.close()
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error deleting unilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateUserUniConfirminS(self, name: str, group: str, userId: str):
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
            
            uni = (
                session.query(UniLevel)
                .filter(UniLevel.groupId == group, UniLevel.name == name)
                .all()
            )
            for m in uni:
                obj = {
                    "unilevelId": m.id,
                    "userId": user.id,
                    "createdBy": "system",
                    "updatedBy": "system",
                }
                userUniLevel = UserUniLevel(**obj)
                session.add(userUniLevel)
                session.commit()
            session.close()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting unilevel: {e}")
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
                session.query(MultiLevel)
                .filter(MultiLevel.groupId == group, MultiLevel.name == name)
                .all()
            )
            for m in multi:
                obj = {
                    "multiLevelId": m.id,
                    "userId": user.id,
                    "createdBy": "system",
                    "updatedBy": "system",
                }
                userMultiLevel = UserMultiLevel(**obj)

                session.add(userMultiLevel)
                session.commit()
            
            session.close()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting unilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUserMultiConfig(self, userId: str):
        session = self.cn.getSession()
        try:
            userMultiLevelId = (
                session.query(UserMultiLevel)
                .filter(UserMultiLevel.userId == userId)
                .all()
            )
            levels = []
            groupId = ""
            for multi in userMultiLevelId:
                userMultiConfig = (
                    session.query(MultiLevel)
                    .filter(MultiLevel.id == multi.multiLevelId)
                    .first()
                )
                groupId = userMultiConfig.groupId
                levels.append(
                    {
                        "level": userMultiConfig.level,
                        "percentage": userMultiConfig.percentage,
                    }
                )
            
            sorted_level = sorted(levels, key=lambda x: x["level"])
            parentConfig = (
                session.query(TierGroups).filter(TierGroups.id == groupId).first()
            )

            return {
                "global_percentage": str(parentConfig.percentage),
                "group_owner": parentConfig.userAttach,
                "levels": sorted_level,
            }
        except Exception as e:
            session.rollback()
            print(f"Error deleting unilevel: {e}")
            return False
        finally:
            self.cn.closeSession(session)
