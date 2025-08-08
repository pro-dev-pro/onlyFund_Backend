
from datetime import datetime
from decimal import Decimal


class TransactionModel:

    def __init__(self):
        self.id: str
        self.avaibleBalance: Decimal
        self.request_amount: Decimal
        self.description: str
        self.createdBy: str
        self.updatedBy: str
        self.createdAt: datetime
        self.updatedAt: datetime
        self.mtAccountId: str
        self.transactionStatusId: str
        self.transactionTypeId: str

    def __json__(self):
        return {
            "id": self.id,
            "avaibleBalance": self.avaibleBalance,
            "request_amount": self.request_amount,
            "description": self.description,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "mtAccountId": self.mtAccountId,
            "transactionStatusId": self.transactionStatusId,
            "transactionTypeId": self.transactionTypeId
        }
