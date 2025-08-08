from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, CheckConstraint, Column, ForeignKey, Integer, String
from sqlalchemy.dialects.mysql import LONGBLOB


class Cerficate(Base, BaseMixin):
    __tablename__ = "cerficate"
    certName = Column(String(50))
    certificateFile = Column(LONGBLOB, nullable=True)
    certificateType = Column(Integer())
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    userId = Column(String(36), ForeignKey("users.id"), primary_key=True)
    isActive = Column(BOOLEAN, unique=False, default=True)

    __table_args__ = (
        CheckConstraint(
            "LENGTH(certificateFile) <= 10485760", name="check_binary_data_size_certificateFile"
        ),
    )

    def __json__(self):
        return {
            "id": self.id,
            "certName": self.certName,
            "certificateType": self.certificateType,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "userId": self.userId,
            "isActive": self.isActive,
        }
