# paguelofacilTransactions.py

from ..base import Base, BaseMixin
from sqlalchemy import Column, Numeric, String, Integer
from sqlalchemy import ForeignKey


class PaguelofacilTransactions(Base, BaseMixin):
    __tablename__ = "paguelofacilTransactions"
    amount = Column(Numeric(precision=10, scale=2))
    status = Column(Integer())
    code = Column(String(50))
    return_url = Column(String(250))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    orderId = Column(String(36), ForeignKey("orders.id"), primary_key=True)

    def __json__(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "status": self.status,
            "code": self.code,
            "return_url": self.return_url,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "orderId": self.orderId,
        }
