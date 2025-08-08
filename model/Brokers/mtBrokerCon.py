from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, Numeric, String
from sqlalchemy import ForeignKey


class MtBrokerCon(Base, BaseMixin):
    __tablename__ = "mtBrokerCon"
    server = Column(String(50))
    login = Column(Integer())
    password = Column(String(50))
    apikey = Column(String(50))

    asMetaquotes = Column(BOOLEAN, unique=False, default=True)
    asMetaquotesfour = Column(BOOLEAN, unique=False, default=True)
    asDxtrader = Column(BOOLEAN, unique=False, default=True)
    asCtrader = Column(BOOLEAN, unique=False, default=True)

    mtBrokerId = Column(String(36), ForeignKey("mtBroker.id"), primary_key=True)

    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "asMetaquotes": self.asMetaquotes,
            "asDxtrader": self.asDxtrader,
            "asMetaquotesfour": self.asMetaquotesfour,
            "asCtrader": self.asCtrader,
            "server": self.server,
            "login": self.login,
            "password": self.password,
            "apikey": self.apikey,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
