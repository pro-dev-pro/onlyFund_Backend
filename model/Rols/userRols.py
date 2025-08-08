# userRols.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, String
from sqlalchemy import ForeignKey


class UserRols(Base, BaseMixin):
    __tablename__ = "userRols"
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    rolId = Column(String(36), ForeignKey("rols.id"), primary_key=True)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "userId": self.userId,
            "rolId": self.rolId,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
