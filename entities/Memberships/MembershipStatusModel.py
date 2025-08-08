
from datetime import datetime
from decimal import Decimal


class MembershipStatusModel:

    def __init__(self):
        self.id: str
        self.status: str
        self.createdBy: str
        self.updatedBy: str
        self.couponTypeId: str
        self.createdAt: datetime
        self.updatedAt: datetime
        self.isActive: bool

    def __json__(self):
        return {
            "id": self.id,
            "status": self.status,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "isActive": self.isActive
        }
