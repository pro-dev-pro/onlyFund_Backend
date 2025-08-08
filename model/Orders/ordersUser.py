# OrdersUser.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, Numeric, String
from sqlalchemy import ForeignKey


class OrdersUser(Base, BaseMixin):
    __tablename__ = "ordersUser"
    userId = Column(
        String(36), ForeignKey("users.id"), primary_key=True, nullable=False
    )
    membershipsId = Column(
        String(36), ForeignKey("memberships.id"), primary_key=True, nullable=False
    )
    orderId = Column(
        String(36), ForeignKey("orders.id"), primary_key=True, nullable=False
    )
    login = Column(String(50))
    currentPhase = Column(Integer(), default=0, nullable=True)
    phaseStatus = Column(Integer(), default=0, nullable=True)
    accountSize = Column(Numeric(precision=10, scale=2), default=0)
    balance = Column(Numeric(precision=10, scale=2), default=0)
    trades = Column(Integer(), default=0, nullable=True)
    customStoploss = Column(BOOLEAN, unique=False, default=False)
    customOveralMaxLoss = Column(Numeric(precision=10, scale=2), default=0)
    customSplitClient = Column(Numeric(precision=10, scale=2), default=0)
    customSplitFirm = Column(Numeric(precision=10, scale=2), default=0)
    customDoubleLevarage = Column(Numeric(precision=10, scale=2), default=0)
    isActive = Column(BOOLEAN, unique=False, default=True)
    asTradingNew = Column(BOOLEAN, unique=False, default=True)
    asTradingWeekend = Column(BOOLEAN, unique=False, default=True)
    createdBy = Column(String(50), default="system")
    updatedBy = Column(String(50), default="system")

    def __json__(self):
        return {
            "id": self.id,
            "userId": self.userId,
            "membershipsId": self.membershipsId,
            "orderId": self.orderId,
            "login": self.login,
            "currentPhase": self.currentPhase,
            "phaseStatus": self.phaseStatus,
            "accountSize": self.accountSize,
            "customOveralMaxLoss": self.customOveralMaxLoss,
            "customStoploss": self.customStoploss,
            "customSplitClient": self.customSplitClient,
            "customSplitFirm": self.customSplitFirm,
            "customDoubleLevarage": self.customDoubleLevarage,
            "asTradingNew": self.asTradingNew,
            "asTradingWeekend": self.asTradingWeekend,
            "isActive": self.isActive,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
        }
