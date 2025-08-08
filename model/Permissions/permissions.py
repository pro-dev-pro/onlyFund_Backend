from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, String
from sqlalchemy import ForeignKey


class Permissions(Base, BaseMixin):
    __tablename__ = "permissions"
    permision_name = Column(String(50))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)
    rolId = Column(String(36), ForeignKey("rols.id"), primary_key=True)

    def __json__(self):
        return {
            "id": self.id,
            "permision_name": self.permision_name,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
