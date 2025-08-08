# coupon.py
from ..base import Base, BaseMixin
from sqlalchemy import (
    BOOLEAN,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    func,
)


class Giveaway(Base, BaseMixin):
    __tablename__ = "giveaway"
    name = Column(String(50))
    code = Column(String(50))
    details = Column(String(50))
    stock = Column(Integer())
    platform = Column(String(50))
    valid_from = Column(DateTime(timezone=True), default=func.now())
    expiration = Column(DateTime(timezone=True), default=func.now())
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)
    membershiptypeId = Column(String(36), ForeignKey("membershiptype.id"), primary_key=True)
    priceRatesId = Column(String(36), ForeignKey("priceRates.id"), primary_key=True)
  
    def __json__(self):
        return {
            "id": self.id,
            "name": self.name,
            "code": self.code,
            "stock": self.stock,
            "details": self.details,
            "platform": self.platform,
            "valid_from": self.valid_from.strftime("%Y-%m-%d"),
            "expiration": self.expiration.strftime("%Y-%m-%d"),
            "membershiptypeId": self.membershiptypeId,
            "priceRatesId": self.priceRatesId,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
