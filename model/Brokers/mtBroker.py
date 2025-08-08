from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, String

class MtBroker(Base, BaseMixin):
    __tablename__ = "mtBroker"
    platformName = Column(String(50))
    brokerName = Column(String(50))
    server = Column(String(50))
    login = Column(Integer())
    
    asMetaquotes = Column(BOOLEAN, unique=False, default=True)
    asMetaquotesfour = Column(BOOLEAN, unique=False, default=True)
    asDxtrader= Column(BOOLEAN, unique=False, default=True)
    asCtrader= Column(BOOLEAN, unique=False, default=True)

    password = Column(String(50))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isDefault = Column(BOOLEAN, unique=False, default=True)
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "platformName":self.platformName,
            "asMetaquotesfour": self.asMetaquotesfour,
            "asMetaquotes": self.asMetaquotes,
            "asDxtrader": self.asDxtrader,
            "asCtrader": self.asCtrader,
            "brokerName": self.brokerName,
            "server": self.server,
            "login": self.login,
            "password": self.password,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isDefault": self.isDefault,
            "isActive": self.isActive,
        }
