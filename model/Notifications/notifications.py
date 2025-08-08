# notifications.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, String
from sqlalchemy import ForeignKey


class Notifications(Base, BaseMixin):
    __tablename__ = "notifications"
    title = Column(String(250))
    details = Column(String(1000))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    notificationStatus = Column(Integer())
    notificationType = Column(Integer())
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "title": self.title,
            "details": self.details,
            "userId": self.userId,
            "notificationStatus": self.notificationStatus,
            "notificationType": self.notificationType,
            "isActive": self.isActive,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
        }
