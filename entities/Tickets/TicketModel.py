
from datetime import datetime
from decimal import Decimal


class TicketModel:

    def __init__(self):
        self.id : str
        self.subject: str
        self.details: str
        self.userId: str
        self.ticketStatusId: str
        self.ticketTypeId: str
        self.createdBy: str
        self.updatedBy: str
        self.createdAt: datetime
        self.updatedAt: datetime
        self.isActive: bool

    def __json__(self):
        return {
        "id":self.id,
        "subject": self.subject,
        "details ": self.details,
        "userId": self.userId,
        "ticketStatusId": self.ticketStatusId,
        "ticketTypeId": self.ticketTypeId,
        "createdBy": self.createdBy,
        "updatedBy": self.updatedBy,
        "createdAt": self.createdAt,
        "updatedAt": self.updatedAt,
        "isActive": self.isActive
        }
