# membershipType.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, String


class MembershipType(Base, BaseMixin):
    __tablename__ = "membershiptype"
    type = Column(String(50))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "type": self.type,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
