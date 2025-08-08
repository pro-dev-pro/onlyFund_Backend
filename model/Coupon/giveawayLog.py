# couponLog.py
from ..base import Base, BaseMixin
from sqlalchemy import Column, ForeignKey, String


class GiveawayLog(Base, BaseMixin):
    __tablename__ = "giveawayLog"

    usedBy = Column(String(36), ForeignKey("users.id"), primary_key=True)
    couponId = Column(String(36), ForeignKey("giveaway.id"), primary_key=True)
    orderId = Column(String(36), ForeignKey("orders.id"), primary_key=True)

    def __json__(self):
        return {
            "id": self.id,
            "usedBy": self.usedBy,
            "couponId": self.couponId,
            "orderId": self.orderId,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
        }
