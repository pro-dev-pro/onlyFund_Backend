from ..base import Base, BaseMixin
from sqlalchemy import (
    BOOLEAN,
    Column,
    DateTime,
    ForeignKey,
    Numeric,
    String,
    Integer,
    func,
)


class Withdrawals(Base, BaseMixin):
    __tablename__ = "withdrawals"

    total = Column(Numeric(precision=10, scale=2))
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    requestedAt = Column(DateTime(timezone=True), default=func.now())
    paymentMethod = Column(String(50))
    withdrawalStatus = Column(Integer())
    sequence = Column(Integer, autoincrement=True)
    isAproved = Column(BOOLEAN, unique=False, default=False)
    isRejected = Column(BOOLEAN, unique=False, default=False)
    razon = Column(String(2000))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "total": self.total,
            "paymentMethod": self.paymentMethod,
            "requestedAt": self.requestedAt.strftime("%Y-%m-%d"),
            "userId": self.userId,
            "withdrawalStatus": self.withdrawalStatus,
            "sequence": self.sequence,
            "isAproved": self.isAproved,
            "isRejected": self.isRejected,
            "razon": self.razon,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
