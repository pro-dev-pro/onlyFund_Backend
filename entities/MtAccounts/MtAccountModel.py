
from datetime import datetime
from decimal import Decimal


class MtAccountModel:

    def __init__(self):

        self.id: str
        self.login: str
        self.initial_balance: Decimal
        self.levarage: int
        self.isLive: bool
        self.userId: str
        self.mtAccountStatusId: str
        self.mtAccountTypeId: str
        self.membershipId: str
        self.isActive: bool
        self.createdAt: datetime
        self.updatedAt: datetime
        self.createdBy: str
        self.updatedBy: str

    def __json__(self):
        return {
            "id": self.id,
            "login ": self.login,
            "initial_balance": self.initial_balance,
            "levarage": self.levarage,
            "isLive": self.isLive,
            "userId": self.userId,
            "mtAccountStatusId": self.mtAccountStatusId,
            "mtAccountTypeId": self.mtAccountTypeId,
            "membershipId": self.membershipId,
            "isActive": self.isActive,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy
        }
