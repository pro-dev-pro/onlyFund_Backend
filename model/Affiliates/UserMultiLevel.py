# multiLevel.py
from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, ForeignKey, String


class UserMultiLevel(Base, BaseMixin):
    __tablename__ = "usermultiLevel"
    multiLevelId = Column(String(36), ForeignKey("multiLevel.id"), primary_key=True)
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "multiLevelId": self.multiLevelId,
            "userId": self.userId,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
