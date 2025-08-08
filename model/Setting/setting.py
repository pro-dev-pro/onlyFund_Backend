from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, String


class Settings(Base, BaseMixin):
    __tablename__ = "settings"
    module = Column(String(250))
    property = Column(String(250))
    value = Column(String(250))
    updatedBy = Column(String(50))
    createdBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "module": self.module,
            "property": self.property,
            "value": self.value,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
