# memberships.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, String
from sqlalchemy import ForeignKey


class Memberships(Base, BaseMixin):
    __tablename__ = "memberships"
    name = Column(String(250))
    description = Column(String(500))
    features = Column(String(5000))
    asAddons = Column(BOOLEAN, unique=False, default=True)
    isPublic = Column(BOOLEAN, unique=False, default=True)
    asVerification = Column(BOOLEAN, unique=False, default=True)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    membershipTypeId = Column( String(36), ForeignKey("membershiptype.id"), primary_key=True )
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "name": self.name,
            "id": self.id,
            "description": self.description,
            "features": self.features,
            "isPublic": self.isPublic,
            "asVerification": self.asVerification,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "membershipTypeId": self.membershipTypeId,
            "isActive": self.isActive,
        }
