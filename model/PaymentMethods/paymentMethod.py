from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Integer, Numeric, String, Text
from sqlalchemy import ForeignKey


class PaymentMethod(Base, BaseMixin):
    __tablename__ = "paymentMethod"
    paymentName = Column(String(50))
    server = Column(String(250))
    key = Column(String(250))
    secret = Column(String(250))
    login = Column(Integer())
    password = Column(String(50))
    token = Column(Text)
    networkFee = Column(Integer())
    type = Column(String(50))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isDefault = Column(BOOLEAN, unique=False, default=True)
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "paymentName": self.paymentName,
            "server": self.server,
            "key":self.key,
            "secret":self.secret,
            "login": self.login,
            "password": self.password,
            "networkFee": self.networkFee,
            "token": self.token,
            "type": self.type,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isDefault": self.isDefault,
            "isActive": self.isActive,
        }
