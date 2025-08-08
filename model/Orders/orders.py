# orders.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, CheckConstraint, Column, Numeric, String
from sqlalchemy import ForeignKey
from sqlalchemy.dialects.mysql import LONGBLOB


class Orders(Base, BaseMixin):
    __tablename__ = "orders"
    total = Column(Numeric(precision=10, scale=2))
    tax = Column(Numeric(precision=10, scale=2))
    unitPrice = Column(Numeric(precision=10, scale=2))
    discount = Column(Numeric(precision=10, scale=2))
    items = Column(String(500))
    details = Column(String(1000))
    orderStatus = Column(String(50))
    orderType = Column(String(50))
    couponCode = Column(String(50))
    affiliateCode = Column(String(50))
    paymentId = Column(String(50))
    paymentMethod = Column(String(50))
    paymentStatus = Column(String(50))
    trasactionId = Column(String(50))
    addons = Column(String(500))
    invoiceFile = Column(LONGBLOB, nullable=True)
    termsAccept = Column(BOOLEAN, unique=False, default=True)
    userId = Column(String(36), ForeignKey("users.id"), nullable=True)
    asInvoice = Column(BOOLEAN, unique=False, default=True)
    asCoupon = Column(BOOLEAN, unique=False, default=True)
    asAffiliate = Column(BOOLEAN, unique=False, default=True)
    asAddons = Column(BOOLEAN, unique=False, default=True)
    isActive = Column(BOOLEAN, unique=False, default=True)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))

    __table_args__ = (
        CheckConstraint(
            "LENGTH(invoiceFile) <= 10485760", name="check_binary_data_size_invoiceFile"
        ),
    )

    def __json__(self):
        return {
            "id": self.id,
            "total": self.total,
            "discount": self.discount,
            "unitPrice": self.unitPrice,
            "items": self.items,
            "details": self.details,
            "orderStatus": self.orderStatus,
            "orderType": self.orderType,
            "couponCode": self.couponCode,
            "affiliateCode": self.affiliateCode,
            "paymentId": self.paymentId,
            "paymentMethod": self.paymentMethod,
            "paymentStatus": self.paymentStatus,
            "trasactionId": self.trasactionId,
            "addons": self.addons,
            "termsAccept": self.termsAccept,
            "userId": self.userId,
            "asInvoice": self.asInvoice,
            "asCoupon": self.asCoupon,
            "asAffiliate": self.asAffiliate,
            "asAddons": self.asAddons,
            "isActive": self.isActive,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
        }
