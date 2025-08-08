# affiliates.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Numeric, String
from sqlalchemy import ForeignKey


class TierGroups(Base, BaseMixin):
    __tablename__ = "tiergroups"
    name = Column(String(50))
    percentage = Column(Numeric(precision=10, scale=2))
    userAttach = Column(String(36))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "name": self.name,
            "percentage": self.percentage,
            "userAttach": self.userAttach,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
