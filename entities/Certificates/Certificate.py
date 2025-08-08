class CerficateModel:
    def __init__(
        self,
        id: str,
        certName: str,
        name: str,
        certificateType: int,
        createdBy: str,
        updatedBy: str,
        userId: str,
        isActive: bool,
        createdAt: str,
        updatedAt: str,
    ):
        self.id = id
        self.certName = certName
        self.name = name
        self.certificateType = certificateType
        self.updatedBy = updatedBy
        self.userId = userId
        self.isActive = isActive
        self.createdBy = createdBy
        self.createdAt = createdAt
        self.updatedAt = updatedAt

    certName: str
    name: str
    certificateType: int
    createdBy: str
    updatedBy: str
    userId: str
    isActive: bool
    createdBy: str
    createdAt: str
    updatedBy: str
    updatedAt: str
