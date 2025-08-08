# coupon.py
from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, DateTime, ForeignKey, Integer, Numeric, String, func


class Coupon(Base, BaseMixin):
    __tablename__ = 'coupon'
    name = Column(String(50))
    code = Column(String(50))
    
    stock = Column(Integer())
    details = Column(String(50))
    valid_from = Column(DateTime(timezone=True), default=func.now())
    expiration = Column(DateTime(timezone=True), default=func.now())
    isPublic = Column(BOOLEAN, unique=False, default=True)
    percentage = Column(Numeric(precision=10, scale=2))

    sharedCommision = Column(BOOLEAN, unique=False, default=True)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)

    def __json__(self):
        return {"id": self.id, 
                "name": self.name, 
                "code": self.code, 
                "stock": self.stock, 
                "details": self.details, 
                "valid_from": self.valid_from.strftime("%Y-%m-%d"), 
                "expiration": self.expiration.strftime("%Y-%m-%d"), 
                "isPublic": self.isPublic, 
                "percentage": str(self.percentage), 
                "sharedCommision": self.sharedCommision, 
                "createdBy": self.createdBy, 
                "updatedBy": self.updatedBy, 
                "createdAt": self.createdAt.strftime("%Y-%m-%d"), 
                "updatedAt": self.updatedAt.strftime("%Y-%m-%d"), 
                "isActive": self.isActive}
