from decimal import Decimal


class PriceRateModel:

    def __init__(self):
        self.id: str
        self.account_size: Decimal
        self.price: Decimal
        self.isActive: bool

    def __json__(self):
        return {
            "id": self.id,
            "account_size": str(self.account_size),
            "price": str(self.price),
            "isActive": self.isActive
        }
