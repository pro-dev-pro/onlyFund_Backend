# tickets.py

from ..base import Base, BaseMixin
from sqlalchemy import Column, String, CheckConstraint, Text
from sqlalchemy import ForeignKey
from sqlalchemy.dialects.mysql import LONGBLOB


class TicketDetail(Base, BaseMixin):
    __tablename__ = "ticketDetail"
    evidence = Column(LONGBLOB, nullable=True)
    entry = Column(Text)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    ticketId = Column(String(36), ForeignKey("tickets.id"), primary_key=True)

    __table_args__ = (
        CheckConstraint("LENGTH(evidence) <= 10485760", name="check_binary_data_size_evidence"),
    )

    def __json__(self):
        return {
            "id": self.id,
            "entry": self.entry,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "ticketId": self.ticketId,
        }
