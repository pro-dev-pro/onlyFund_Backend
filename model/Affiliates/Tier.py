# tier.py
from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, ForeignKey, Integer, Numeric, String, func


class Tier(Base, BaseMixin):
    __tablename__ = "tier"
    name = Column(String(50))
    tierType = Column(Integer())
    minAmount = Column(Numeric(precision=10, scale=2))
    maxAmount = Column(Numeric(precision=10, scale=2))
    percentage = Column(Numeric(precision=10, scale=2))
    minWithdrawalAmount = Column(Numeric(precision=10, scale=2))
    withdrawalDay= Column(Integer())
    minOrder = Column(Integer())
    maxOrder = Column(Integer())
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)
    groupId = Column(
        String(36), ForeignKey("tiergroups.id"), primary_key=True, unique=True
    )

    def __json__(self):
        return {
            "id": self.id,
            "name": self.name,
            "groupId": self.groupId,
            "tierType": self.tierType,
            "minAmount": self.minAmount,
            "maxAmount": self.maxAmount,
            "percentage": self.percentage,
            "minWithdrawalAmount": self.minWithdrawalAmount,
            "withdrawalDay": self.withdrawalDay,
            "minOrder": self.minOrder,
            "maxOrder": self.maxOrder,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
