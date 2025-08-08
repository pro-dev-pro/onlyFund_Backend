# tickets.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, String
from sqlalchemy import ForeignKey


class Tickets(Base, BaseMixin):
    __tablename__ = "tickets"
    ticketSeq = Column(Integer(), autoincrement=True)
    subject = Column(String(250))
    details = Column(String(1000))
    priority = Column(Integer())
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)
    userId = Column(String(36), ForeignKey("users.id"), nullable=True)
    ticketStatus = Column(Integer())
    ticketType = Column(Integer())

    def __json__(self):
        return {
            "id": self.id,
            "ticketSeq": self.ticketSeq,
            "subject": self.subject,
            "details": self.details,
            "priority": self.priority,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "ticketType": self.ticketType,
            "ticketStatus": self.ticketStatus,
            "isActive": self.isActive,
            "userId": self.userId,
        }
