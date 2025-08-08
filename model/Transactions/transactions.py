# transactions.py

from ..base import Base, BaseMixin
from sqlalchemy import Column, Integer, Numeric, String
from sqlalchemy import ForeignKey


class Transactions(Base, BaseMixin):
    __tablename__ = "transactions"
    avaibleBalance = Column(Numeric(precision=10, scale=2))
    request_amount = Column(Numeric(precision=10, scale=2))
    description = Column(String(1000))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    mtAccountId = Column(String(36), ForeignKey("mtAccounts.id"), primary_key=True)
    transactionStatus = Column(Integer())
    transactionType = Column(Integer())

    def __json__(self):
        return {
            "id": self.id,
            "avaibleBalance": self.avaibleBalance,
            "request_amount": self.request_amount,
            "description": self.description,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "mtAccountId": self.mtAccountId,
            "transactionStatus": self.transactionStatus,
            "transactionType": self.transactionType,
        }
