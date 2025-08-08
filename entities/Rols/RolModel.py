
from datetime import datetime
from decimal import Decimal


class RolModel:

    def __init__(self):
        self.id: str
        self.rol_name: str
        self.userId: str
        self.createdBy: str
        self.updatedBy: str
        self.createdAt: datetime
        self.updatedAt: datetime
        self.isActive: bool

    def __json__(self):
        return {
            "id": self.id,
            "rol_name": self.rol_name,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "isActive": self.isActive
        }
