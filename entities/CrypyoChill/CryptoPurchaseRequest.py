class Passthrough:
    first_name: str = ""
    last_name: str = ""
    email: str = ""
    total: float = 0
    tax: float = 0
    discount: float = 0
    unitPrice: float = 0
    item: str = ""
    couponCode: str = ""
    affiliateCode: str = ""
    addons: str = ""
    userId: str = ""
    membershipId = ""
    priceRateId = ""


class CryptoPurchaseRequest:
    def __init__(
        self,
        amount: str = None,
        currency: str = None,
        kind: str = None,
        notes: str = None,
        profile_id: str = None,
        passthrough: Passthrough = None,
        reference_id: str = None,
    ):
        self.amount: str = amount
        self.currency: str = currency
        self.kind: str = kind
        self.notes: str = notes
        self.profile_id: str = profile_id
        self.passthrough: Passthrough = passthrough
        self.reference_id: str = reference_id
