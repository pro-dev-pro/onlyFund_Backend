# priceRates.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, ForeignKey, Numeric, String


class PriceRates(Base, BaseMixin):
    __tablename__ = "priceRates"
    account_size = Column(Numeric(precision=10, scale=2))
    price = Column(Numeric(precision=10, scale=2))
    customLevarage = Column(Numeric(precision=10, scale=2))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    membershipTypeId = Column( String(36), ForeignKey("membershiptype.id"), primary_key=True )
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "account_size": str(self.account_size),
            "price": str(self.price),
            "customLevarage": self.customLevarage,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "membershipTypeId": self.membershipTypeId,
            "isActive": self.isActive,
        }
