# addons.py

from ..base import Base, BaseMixin
from sqlalchemy import Column, ForeignKey, String


class OrderAddonsLog(Base, BaseMixin):
    __tablename__ = "orderAddonsLog"
    orderId = Column(String(36), ForeignKey("orders.id"), primary_key=True)
    addonsId = Column(String(36), ForeignKey("addons.id"), primary_key=True)

    def __json__(self):
        return {
            "id": self.id,
            "addonsId": self.addonsId,
            "orderId": self.orderId,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
        }
