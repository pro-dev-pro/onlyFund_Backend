class MtUserModel:
    def __init__(
        self,
        password=None,
        passwordInvestor=None,
        group=None,
        name=None,
        email=None,
        comment=None,
        leverage=None,
        firstName=None,
        lastName=None,
        login=None,
    ):

        self.password: str = password
        self.passwordInvestor: str = passwordInvestor
        self.group: str = group
        self.name: str = name
        self.email: str = email
        self.comment: str = comment
        self.leverage: int = leverage
        self.firstName: str = firstName
        self.lastName: str = lastName
        self.login: int = login

    def __json__(self):
        return {
            "password": self.password,
            "passwordInvestor": self.passwordInvestor,
            "group": self.group,
            "name": self.name,
            "email": self.email,
            "comment": self.comment,
            "leverage": int(self.leverage),
            "firstName": self.firstName,
            "lastName": self.lastName
        }
