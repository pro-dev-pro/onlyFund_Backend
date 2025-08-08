from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, String, Text


class EmailTemplate(Base, BaseMixin):
    __tablename__ = "emailTemplate"
    templateName = Column(String(50))
    template = Column(Text)
    type = Column(String(50))
    language = Column(String(50))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "templateName": self.templateName,
            "template": self.template,
            "type": self.type,
            "language": self.language,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
