
from datetime import datetime
from decimal import Decimal


class PaguelofacilTransactionModel:

    def __init__(self):
        self.id: str
        self.amount: Decimal
        self.status: int
        self.code: str
        self.return_url: str
        self.createdBy: str
        self.updatedBy: str
        self.createdAt: datetime
        self.updatedAt: datetime
        self.orderId: str

    def __json__(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "status": self.status,
            "code": self.code,
            "return_url": self.return_url,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "orderId": self.orderId
        }
