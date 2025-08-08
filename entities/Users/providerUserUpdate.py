

class ProviderUserUpdate:

    def __init__(self):
        self.blocked: str
        self.email: str
        self.family_name: str
        self.given_name: str
        self.name: str
        self.nickname: str
        self.picture: str
        self.connection: str
        self.client_id: str

    def __json__(self):
        {
            "blocked": self.blocked,
            "email": self.email,
            "family_name": self.family_name,
            "given_name": self.given_name,
            "name": self.name,
            "nickname": self.nickname,
            "picture": self.picture,
            "user_metadata": {},
            "app_metadata": {},
            "connection": self.connection,
            "client_id": self.client_id
        }
