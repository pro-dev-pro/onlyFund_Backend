# logHandler.py
from ..base import Base, BaseMixin
from sqlalchemy import Column, String


class LogHandler(Base, BaseMixin):
    __tablename__ = 'logHandler'
    code = Column(String(50))
    message = Column(String(500))
    exception = Column(String(500))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))

    def __json__(self):
        return {"id": self.id, "code": self.message, "message": self.message, "exception": self.exception, "createdBy": self.createdBy, "updatedBy": self.updatedBy, "createdAt": self.createdAt.strftime("%Y-%m-%d"), "updatedAt": self.updatedAt.strftime("%Y-%m-%d")}
