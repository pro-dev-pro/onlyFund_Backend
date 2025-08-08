# clientDashboardModel.py
from datetime import datetime
from decimal import Decimal
from typing import List


class AffiliatePercentageModel:

    def __init__(self):
        self.id: str
        self.userId: str
        self.userReferedId: str
        self.affiliatePercentageId: str
        self.createdBy: str
        self.updatedBy: str
        self.createdAt: datetime
        self.updatedAt: datetime
        self.isActive: bool

    def __json__(self):
        return {
            "id": self.id,
            "userId": self.userId,
            "userReferedId": self.userReferedId,
            "affiliatePercentageId": self.affiliatePercentageId,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "isActive": self.isActive
        }
