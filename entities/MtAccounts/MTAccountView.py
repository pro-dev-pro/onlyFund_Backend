import decimal


class MTAccountView:
    def __init__(
        self,
        id: str = None,
        login: str = None,
        group: str = None,
        password: str = None,
        initial_balance: str = None,
        levarage: int = None,
        isLive: bool = None,
        userId: str = None,
        membershipId: str = None,
        challengeName: str = None,
        isActive: bool = None,
        createdAt: str = None,
        updatedAt: str = None,
        createdBy: str = None,
        updatedBy: str = None,
    ):
        self.id: str = id
        self.login: str = login
        self.group: str = group
        self.password: str = password
        self.initial_balance: str = initial_balance
        self.levarage: str = levarage
        self.isLive: bool = isLive
        self.userId: str = userId
        self.membershipId: str = membershipId
        self.challengeName: str = challengeName
        self.isActive: bool = isActive
        self.createdAt: str = createdAt
        self.updatedAt: str = updatedAt
        self.createdBy: str = createdBy
        self.updatedBy: str = updatedBy

    def __json__(self):
        return {
            "id": self.id,
            "login": self.login,
            "group": self.group,
            "initial_balance": str(self.initial_balance),
            "levarage": str(self.levarage),
            "isLive": self.isLive,
            "userId": self.userId,
            "membershipId": self.membershipId,
            "challengeName": self.challengeName,
            "isActive": self.isActive,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
        }
