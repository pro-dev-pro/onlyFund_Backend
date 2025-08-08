class ProviderUsers:

    def __init__(self):
        self.email: str
        self.given_name: str
        self.family_name: str
        self.name: str
        self.username: str
        self.connection: str
        self.password: str
        self.username: str

    def __json__(self):
        {
            "email": self.email,
            "given_name": self.given_name,
            "family_name": self.family_name,
            "name": self.name,
            "nickname": self.username,
            "connection": self.connection,
            "password": self.password,
            "username": self.username
        }
