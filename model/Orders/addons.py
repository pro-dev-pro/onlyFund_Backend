# addons.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, ForeignKey, Numeric, String


class Addons(Base, BaseMixin):
    __tablename__ = "addons"
    name = Column(String(50))
    description = Column(String(1000))
    priceType = Column(BOOLEAN, unique=False, default=False)
    amount = Column(Numeric(precision=10, scale=2))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    priceRateId = Column(
        String(36), ForeignKey("priceRates.id"), primary_key=True, nullable=True
    )
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "priceRateId": self.priceRateId,
            "priceType": self.priceType,
            "amount": str(self.amount),
            "isActive": self.isActive,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
        }
