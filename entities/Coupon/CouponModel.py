
from datetime import datetime
from decimal import Decimal


class CouponModel:

    def __init__(self):
        self.id: str
        self.name: str
        self.porcentage: Decimal
        self.details: str
        self.createdBy: str
        self.updatedBy: str
        self.couponTypeId: str
        self.createdAt: datetime
        self.updatedAt: datetime
        self.isActive: bool

    def __json__(self):
        return {
            "id": self.id,
            "name": self.name,
            "porcentage": self.porcentage,
            "details": self.details,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "isActive": self.isActive
        }
