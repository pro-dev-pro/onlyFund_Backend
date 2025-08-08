# affiliates.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Numeric, String
from sqlalchemy import ForeignKey


class Affiliates(Base, BaseMixin):
    __tablename__ = "affiliates"
    commissionType = Column(String(50))
    earnedComission = Column(Numeric(precision=10, scale=2))
    totalCost = Column(Numeric(precision=10, scale=2))
    customLevel = Column(BOOLEAN, unique=False, default=True)
    customTier = Column(BOOLEAN, unique=False, default=True)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    userReferedId = Column(String(36), ForeignKey("users.id"), nullable=True)
    tierGroupId = Column(String(36), ForeignKey("tiergroups.id"), nullable=True)
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "commissionType": self.commissionType,
            "earnedComission": self.earnedComission,
            "totalCost": self.totalCost,
            "customLevel": self.customLevel,
            "customTier": self.customTier,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "userId": self.userId,
            "userReferedId": self.userReferedId,
            "tierGroupId": self.tierGroupId,
            "isActive": self.isActive,
        }
