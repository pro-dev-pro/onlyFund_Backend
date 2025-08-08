# coupon.py
from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, CheckConstraint, ForeignKey, String
from sqlalchemy.dialects.mysql import LONGBLOB


class Kyc(Base, BaseMixin):
    __tablename__ = "kycs"
    document = Column(String(50))
    doc_front = Column(LONGBLOB, nullable=True)
    doc_back = Column(LONGBLOB, nullable=True)
    doc_selfie = Column(LONGBLOB, nullable=True)
    doc_bill = Column(LONGBLOB, nullable=True)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    rejectReason = Column(String(500))
    isRejected = Column(BOOLEAN, unique=False, default=False)
    isAproved = Column(BOOLEAN, unique=False, default=False)
    isActive = Column(BOOLEAN, unique=False, default=True)
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)

    __table_args__ = (
        CheckConstraint(
            "LENGTH(doc_front) <= 10485760", name="check_binary_data_size_doc_front"
        ),
        CheckConstraint(
            "LENGTH(doc_back) <= 10485760", name="check_binary_data_size_doc_back"
        ),
        CheckConstraint(
            "LENGTH(doc_selfie) <= 10485760", name="check_binary_data_size_doc_selfie"
        ),
        CheckConstraint(
            "LENGTH(doc_bill) <= 10485760", name="check_binary_data_size_doc_bill"
        ),
    )

    def __json__(self):
        return {
            "id": self.id,
            "document": self.document,
            "doc_front": self.doc_front,
            "doc_back": self.doc_back,
            "doc_selfie": self.doc_selfie,
            "doc_bill": self.doc_bill,
            "isAproved": self.isAproved,
            "rejectReason": self.rejectReason,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "isRejected": self.isRejected,
            "userId": self.userId,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
