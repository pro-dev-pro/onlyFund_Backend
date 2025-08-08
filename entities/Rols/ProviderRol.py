class ProviderRol:

    def __init__(self):
        self.id: str
        self.name: str
        self.description: str

    def __json__(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description
        }
