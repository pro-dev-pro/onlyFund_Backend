# dxTradeAccounts.py
from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, DateTime, ForeignKey, Integer, Numeric, String, func

class DxtAccounts(Base, BaseMixin):
    __tablename__ = "dxtAccounts"
    login = Column(String(50))
    password = Column(String(50))
    clearingCode = Column(String(50))
    accountCode = Column(String(50))
    brokerCode = Column(String(50))
    type = Column(String(50))
    status = Column(String(50))
    accountCashType = Column(String(50))
    expirationDate = Column(DateTime(timezone=True), default=func.now())
    accountType = Column(String(50))
    currency = Column(String(50))
    balance = Column(Numeric(precision=10, scale=2))
    credit = Column(Numeric(precision=10, scale=2))
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    membershipId = Column(String(36), ForeignKey("memberships.id"), primary_key=True)

    def __json__(self):
            return {
                "login": self.login,
                "password": self.password,
                "clearingCode": self.clearingCode,
                "accountCode": self.accountCode,
                "brokerCode": self.brokerCode,
                "type": self.type,
                "status": self.status,
                "accountCashType": self.accountCashType,
                "expirationDate": self.expirationDate.strftime("%Y-%m-%d"), 
                "accountType": self.accountType,
                "currency": self.currency,
                "balance": str(self.balance),
                "credit": str(self.credit)
            }