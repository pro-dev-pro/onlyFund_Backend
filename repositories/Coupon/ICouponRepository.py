from abc import ABC, abstractmethod
import datetime
from model.Coupon.coupon import Coupon


class ICouponRepository(ABC):

    @abstractmethod
    def createCoupon(self, coupon: Coupon):
        pass

    @abstractmethod
    def updateCoupon(self, coupon: Coupon):
        pass

    @abstractmethod
    def deleteCoupons(self, id: str):
        pass

    @abstractmethod
    def getCouponStat(self, username: str):
        pass

    @abstractmethod
    def getCouponbyId(self, id: str):
        pass

    @abstractmethod
    def getCouponbyCode(self, code: str):
        pass

    @abstractmethod
    def getCoupons(self):
        pass
    @abstractmethod
    def getCouponsFiltered(self, fromdate: datetime, todate: datetime):
        pass

    @abstractmethod
    def getMyCoupons(self, username: str):
        pass

    @abstractmethod
    def registerCoupon(self, code: str):
        pass

    @abstractmethod
    def existCoupon(self, code: str):
        pass

    @abstractmethod
    def isUsedCoupon(self, code: str):
        pass
