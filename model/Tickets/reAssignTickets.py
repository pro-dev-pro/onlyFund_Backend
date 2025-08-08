# tickets.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, String
from sqlalchemy import ForeignKey


class ReAssignTickets(Base, BaseMixin):
    __tablename__ = "reAssignTickets"
    isActive = Column(BOOLEAN, unique=False, default=True)
    currentUserId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    newUserId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    ticketId = Column(String(36), ForeignKey("tickets.id"), primary_key=True)

    def __json__(self):
        return {
            "id": self.id,
            "createdBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
            "currentUserId": self.currentUserId,
            "newUserId": self.userId,
            "ticketId": self.ticketId,
        }
