from datetime import datetime
from decimal import Decimal


class OrderModel:

    def __init__(self):
        self.id: str
        self.total: Decimal
        self.details: str
        self.userId: str
        self.orderStatusId: str
        self.orderTypeId: str
        self.isActive: bool
        self.createdAt: datetime
        self.updatedAt: datetime
        self.createdBy: str
        self.updatedB: str

    def __json__(self):
        return {
            "id": self.id,
            "total": self.total,
            "details": self.details,
            "userId": self.userId,
            "orderStatusId": self.orderStatusId,
            "orderTypeId": self.orderTypeId,
            "isActive": self.isActive,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
        }


class MeMtAccounts:

    def __init__(self):

        self.accountSize: Decimal
        self.balance: Decimal
        self.status: str
        self.trades: int
        self.challenge: str
        self.login: int

    def __json__(self):
        return {
            "accountSize": self.accountSize,
            "balance": self.balance,
            "status": self.status,
            "trades": self.trades,
            "challenge": self.challenge,
            "login": int,
        }
