import datetime
import json
from model.Coupon.giveaway import Giveaway
from dotenv import load_dotenv
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
import os
import sys
from helpers.connectionDB import ConnectionDB

from model.Coupon.giveawayLog import GiveawayLog
from repositories.Coupon.IGiveAwayRepository import IGiveawayRepository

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
        "code": obj.code,
        "stock": str(obj.stock),
        "details": obj.details,
        "platform": obj.platform,
        "valid_from": obj.valid_from.strftime("%Y-%m-%d"),
        "expiration": obj.expiration.strftime("%Y-%m-%d"),
        "membershiptypeId": obj.membershiptypeId,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


class GiveawayRepository(IGiveawayRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createGiveaway(self, giveaway: Giveaway):
        session = self.cn.getSession()
        try:
            session.add(giveaway)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating giveaway: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateGiveaway(self, giveaway: Giveaway):
        session = self.cn.getSession()
        try:
            old_giveaway = session.query(Giveaway).filter_by(id=giveaway.id).first()
            old_giveaway.name = giveaway.name
            old_giveaway.code = giveaway.code
            old_giveaway.membershiptypeId= giveaway.membershiptypeId
            old_giveaway.priceRatesId= giveaway.priceRatesId
            old_giveaway.platform= giveaway.platform
            old_giveaway.details = giveaway.details
            old_giveaway.valid_from = giveaway.valid_from
            old_giveaway.expiration = giveaway.expiration
            old_giveaway.stock = giveaway.stock
            old_giveaway.updatedBy = giveaway.updatedBy
            old_giveaway.updatedAt = func.now()
            old_giveaway.isActive = giveaway.isActive
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error updating giveaway: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteGiveaways(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Giveaway).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting giveaway: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getGiveawaybyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Giveaway).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getGiveawaybyCode(self, code: str):
        session = self.cn.getSession()
        try:
            result = session.query(Giveaway).filter_by(code=code).first()
            return result.__json__()
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getGiveaways(self):
        session = self.cn.getSession()
        try:
            list = session.query(Giveaway).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
        
    def getGiveawaysFiltered(self, fromdate: datetime, todate: datetime):
        session = self.cn.getSession()
        try:
            list = session.query(Giveaway).filter(Giveaway.updatedAt.between(fromdate, todate)).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMyGiveaway(self, username: str):
        session = self.cn.getSession()
        try:
            list = session.query(Giveaway).filter_by(createdBy=username).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def registerCoupon(self, code: str, userId: str, orderId: str):
        session = self.cn.getSession()
        try:
            old_coupon = session.query(Giveaway).filter_by(code=code).first()
            old_coupon.stock -= 1
            session.commit()
            couponLog = GiveawayLog()
            couponLog.usedBy = userId
            couponLog.orderId = orderId
            couponLog.couponId = old_coupon.id
            couponLog.createdAt = func.now()
            couponLog.updatedAt = func.now()
            session.add(couponLog)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error registering coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def existGiveaway(self, code: str):
        session = self.cn.getSession()
        try:
            result = session.query(Giveaway).filter_by(code=code).count()
            if result == 0:
                return False
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def isUsedGiveaway(self, code: str, userId: str):
        session = self.cn.getSession()
        try:
            coupon = session.query(Giveaway).filter_by(code=code).first()
            val = (
                session.query(GiveawayLog)
                .filter_by(couponId=coupon.id, usedBy=userId)
                .count()
            )
            return val
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
