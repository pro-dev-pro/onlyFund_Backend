
from datetime import datetime
from decimal import Decimal


class NotificationModel:

    def __init__(self):
        self.id: str
        self.title: str
        self.details: str
        self.userId: str
        self.notificationStatusId: str
        self.notificationTypeId: str
        self.isActive: bool
        self.createdAt: datetime
        self.updatedAt: datetime
        self.createdBy: str
        self.updatedB: str

    def __json__(self):
        return {
            "id": self.id,
            "type": self.type,
            "title": self.title,
            "details": self.details,
            "userId": self.userId,
            "notificationStatusId": self.notificationStatusId,
            "notificationTypeId": self.notificationTypeId,
            "isActive": self.isActive,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy
        }
