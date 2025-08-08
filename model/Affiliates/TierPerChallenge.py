# affiliates.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, String
from sqlalchemy import ForeignKey


class TierPerChallenge(Base, BaseMixin):
    __tablename__ = "tierperchallenge"
    name = Column(String(50))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)
    tierId = Column(
        String(36), ForeignKey("tier.id"), primary_key=True, nullable=False
    )
    membershipsId = Column(
        String(36), ForeignKey("memberships.id"), primary_key=True, nullable=False
    )

    def __json__(self):
        return {
            "id": self.id,
            "name": self.name,
            "tierId":self.tierId,
            "membershipsId":self.membershipsId,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
