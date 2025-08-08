# clientDashboardModel.py
from datetime import datetime
from decimal import Decimal
from typing import List


class AffiliateModel:

    def __init__(self):
        self.id: str
        self.name: str
        self.porcentageL1: Decimal
        self.porcentageL2: Decimal
        self.createdBy: str
        self.updatedBy: str
        self.createdAt: datetime
        self.updatedAt: datetime
        self.isActive: bool

    def __json__(self):
        return {
            "id": self.id,
            "name": self.name,
            "porcentageL1": self.porcentageL1,
            "porcentageL2": self.porcentageL2,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "isActive": self.isActive
        }
