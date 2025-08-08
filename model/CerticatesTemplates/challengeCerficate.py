from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, String, Text


class ChallengeCerficate(Base, BaseMixin):
    __tablename__ = "challengeCerficate"
    certName = Column(String(50))
    template = Column(Text)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isDefault = Column(BOOLEAN, unique=False, default=True)
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "certName": self.certName,
            "template": self.template,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isDefault": self.isDefault,
            "isActive": self.isActive,
        }
