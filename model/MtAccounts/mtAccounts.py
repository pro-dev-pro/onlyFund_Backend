# mtAccounts.py
from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, Numeric, String
from sqlalchemy import ForeignKey


class MtAccounts(Base, BaseMixin):
    __tablename__ = "mtAccounts"
    login = Column(String(50))
    password = Column(String(50))
    group = Column(String(250))
    initial_balance = Column(Numeric(precision=10, scale=2))
    levarage = Column(String(50))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isLive = Column(BOOLEAN, unique=False, default=True)
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    membershipId = Column(String(36), ForeignKey("memberships.id"), primary_key=True)
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "login": self.login,
            "group": self.group,
            "password": self.password,
            "initial_balance": str(self.initial_balance),
            "levarage": self.levarage,
            "isLive": self.isLive,
            "userId": self.userId,
            "membershipId": self.membershipId,
            "isActive": self.isActive,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
        }
