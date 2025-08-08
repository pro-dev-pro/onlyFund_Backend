# balancequity.py
from ..base import Base, BaseMixin
from sqlalchemy import Column, Numeric, String


class BalancEquity(Base, BaseMixin):
    __tablename__ = "balancequity"
    login = Column(String(50))
    max_Equity = Column(Numeric(precision=10, scale=2))
    min_Equity = Column(Numeric(precision=10, scale=2))
    balance = Column(Numeric(precision=10, scale=2))

    def __json__(self):
        return {
            "id": self.id,
            "login": self.login,
            "max_Equity": self.max_Equity,
            "min_Equity": self.min_Equity,
            "balance": self.balance,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
        }
