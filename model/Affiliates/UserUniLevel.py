# multiLevel.py
from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, ForeignKey, Integer, Numeric, String


class UserUniLevel(Base, BaseMixin):
    __tablename__ = "userunilevel"
    unilevelId = Column(String(36), ForeignKey("unilevel.id"), primary_key=True)
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "unilevelId": self.unilevelId,
            "userId": self.userId,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
