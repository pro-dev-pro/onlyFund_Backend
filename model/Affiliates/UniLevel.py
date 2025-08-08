# multiLevel.py
from ..base import Base, BaseMixin
from sqlalchemy import (
    BOOLEAN,
    Column,
    ForeignKey,
    Integer,
    Numeric,
    String,
    func,
)


class UniLevel(Base, BaseMixin):
    __tablename__ = "unilevel"
    name = Column(String(50))
    level = Column(Integer(), default=1)
    percentage = Column(Numeric(precision=10, scale=2))
    minWithdrawalAmount = Column(Numeric(precision=10, scale=2))
    withdrawalDay= Column(Integer())
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)
    groupId = Column(
        String(36), ForeignKey("tiergroups.id"), primary_key=True, nullable=False
    )

    def __json__(self):
        return {
            "id": self.id,
            "name": self.name,
            "level": self.level,
            "groupId": self.groupId,
            "percentage": self.percentage,
            "minWithdrawalAmount": self.minWithdrawalAmount,
            "withdrawalDay": self.withdrawalDay,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
