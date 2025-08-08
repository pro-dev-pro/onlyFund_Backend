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


class Payout(Base, BaseMixin):
    __tablename__ = "payout"

    total = Column(Numeric(precision=10, scale=2))
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    requestedAt = Column(DateTime(timezone=True), default=func.now())
    paymentMethod = Column(String(50))
    payoutstatus = Column(Integer())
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
            "payoutstatus": self.payoutstatus,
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
