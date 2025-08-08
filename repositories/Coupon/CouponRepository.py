import datetime
from decorators import db_transaction
from model.Coupon.coupon import Coupon
import json
from dotenv import load_dotenv
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
import os
import sys
from model.Coupon.couponLog import CouponLog
from model.Users.users import Users
from repositories.BaseRepository import BaseRepository
from repositories.Coupon.ICouponRepository import ICouponRepository
from helpers.connectionDB import ConnectionDB

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


def to_list_json(obj):
    return {
        "id": obj.id,
        "name": obj.name,
        "code": obj.code,
        "percentage": str(obj.percentage),
        "stock": obj.stock,
        "details": obj.details,
        "valid_from": obj.valid_from.strftime("%Y-%m-%d"),
        "expiration": obj.expiration.strftime("%Y-%m-%d"),
        "isPublic": obj.isPublic,
        "sharedCommision": obj.sharedCommision,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
        "userId ": obj.userId,
    }


class CouponRepository(ICouponRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createCoupon(self, coupon):
        session = self.cn.getSession()
        try:
            session.add(coupon)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateCoupon(self, coupon: Coupon):
        session = self.cn.getSession()
        try:
            old_coupon = session.query(Coupon).filter_by(id=coupon.id).first()

            old_coupon.name = coupon.name
            old_coupon.code = coupon.code
            old_coupon.details = coupon.details
            old_coupon.valid_from = coupon.valid_from
            old_coupon.expiration = coupon.expiration
            old_coupon.stock = coupon.stock
            old_coupon.percentage = coupon.percentage
            old_coupon.isPublic = coupon.isPublic
            old_coupon.sharedCommision = coupon.sharedCommision
            old_coupon.updatedBy = coupon.updatedBy
            old_coupon.updatedAt = func.now()
            old_coupon.isActive = coupon.isActive
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error updating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteCoupons(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Coupon).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getCouponbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Coupon).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error getting coupon by ID: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getCouponbyCode(self, code: str):
        session = self.cn.getSession()
        try:
            result = session.query(Coupon).filter_by(code=code).first()
            return result.__json__()
        except Exception as e:
            session.rollback()
            print(f"Error getting coupon by code: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def existCoupon(self, code: str):
        session = self.cn.getSession()
        try:
            result = session.query(Coupon).filter_by(code=code).count()
            return result != 0
        except Exception as e:
            session.rollback()
            print(f"Coupon doesn't exist: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getCoupons(self):
        session = self.cn.getSession()
        try:
            list = session.query(Coupon).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error getting coupons: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getCouponsFiltered(self, fromdate: datetime, todate: datetime):
        session = self.cn.getSession()
        try:
            list = (
                session.query(Coupon)
                .filter(Coupon.updatedAt.between(fromdate, todate))
                .all()
            )
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error getting coupons filtered: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMyCoupons(self, username: str):
        session = self.cn.getSession()
        try:
            list = session.query(Coupon).filter_by(createdBy=username).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error getting my coupons: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getCouponStat(self, username: str):
        session = self.cn.getSession()
        try:
            avaible = (
                session.query(func.sum(Coupon.stock))
                .filter(Coupon.createdBy == username)
                .scalar()
                or 0
            )
            used = (
                session.query(Coupon)
                .filter(Coupon.createdBy == username)
                .filter(~Coupon.id.in_(session.query(CouponLog.couponId)))
                .count()
                or 0
            )
            expired = (
                session.query(Coupon).filter(Coupon.expiration < func.now()).count()
                or 0
            )
            return {
                "avaible": str(avaible),
                "used": str(used),
                "expired": str(expired),
            }
        except Exception as e:
            session.rollback()
            print(f"Error getting coupons stats: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def registerCoupon(self, code: str, userId: str, orderId: str):
        session = self.cn.getSession()
        try:
            old_coupon = session.query(Coupon).filter_by(code=code).first()
            old_coupon.stock -= 1
            session.commit()
            couponLog = CouponLog()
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

    def isUsedCoupon(self, code: str, userId: str):
        session = self.cn.getSession()
        try:
            coupon = session.query(Coupon).filter_by(code=code).first()
            val = (
                session.query(CouponLog)
                .filter_by(couponId=coupon.id, usedBy=userId)
                .count()
            )
            return val
        except Exception as e:
            session.rollback()
            print(f"Error determining if coupon is used or not: {e}")
            return False
        finally:
            self.cn.closeSession(session)
