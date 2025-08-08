# foreignOrders.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, Numeric, String


class ForeignOrders(Base, BaseMixin):
    __tablename__ = 'foreignOrders'
    total = Column(Numeric(precision=10, scale=2))
    items = Column(String(500))
    details = Column(String(1000))
    billingInfo = Column(String(5000))
    orderStatus = Column(Integer())
    orderType = Column(Integer())
    couponCode = Column(String(50))
    paymentMethod = Column(String(50))
    paymentStatus = Column(Integer())
    trasactionId = Column(String(50))
    termsAccept = Column(BOOLEAN, unique=False, default=True)
    asCoupon = Column(BOOLEAN, unique=False, default=True)
    isActive = Column(BOOLEAN, unique=False, default=True)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))

    def __json__(self):
        return {"id": self.id, "total": str(self.total), "items": self.items, "details": self.details, "billingInfo": self.billingInfo, "orderStatus": self.orderStatus, "orderType": self.orderType, "couponCode": self.couponCode, "paymentMethod": self.paymentMethod, "paymentStatus": self.paymentStatus, "trasactionId": self.trasactionId, "termsAccept": self.termsAccept, "asCoupon": self.asCoupon, "isActive": self.isActive, "createdBy": self.createdBy, "updatedBy": self.updatedBy, "createdAt": self.createdAt.strftime("%Y-%m-%d"), "updatedAt": self.updatedAt.strftime("%Y-%m-%d")}
