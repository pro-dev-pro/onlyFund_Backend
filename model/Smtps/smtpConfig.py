from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, Numeric, String, Text
from sqlalchemy import ForeignKey


class SmtpConfig(Base, BaseMixin):
    __tablename__ = "smtpConfig"
    smtpName = Column(String(50))
    server = Column(String(250))
    login = Column(String(50))
    password = Column(String(50))
    port = Column(Integer())
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isDefault = Column(BOOLEAN, unique=False, default=True)
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "smtpName": self.smtpName,
            "server": self.server,
            "login": self.login,
            "password": self.password,
            "port": self.port,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isDefault": self.isDefault,
            "isActive": self.isActive,
        }
