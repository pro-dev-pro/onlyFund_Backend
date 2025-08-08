from typing import List
from entities.PriceRates.PriceRateModel import PriceRateModel


class MembershipTypeModel:

    def __init__(self):
        self.id: str
        self.type: str
        self.priceRates: List[PriceRateModel]
        self.isActive: bool

    def __json__(self):
        return {
            "id": self.id,
            "type": self.type,
            "priceRates": self.priceRates,
            "isActive": self.isActive
        }
