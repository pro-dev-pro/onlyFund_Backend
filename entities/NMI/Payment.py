class Payment:
    def __init__(
        self,
        name: str = None,
        cnumber: int = None,
        expiryYear: str = None,
        expiryMonth: str = None,
        cvc: int = None,
    ):

        self.name = name
        self.cnumber = cnumber
        self.expiryYear = expiryYear
        self.expiryMonth = expiryMonth
        self.cvc = cvc

    def __json__(self):
        return {
            "name": self.name,
            "cnumber": self.cnumber,
            "expiryYear": self.expiryYear,
            "expiryMonth": self.expiryMonth,
            "cvc": self.cvc,
        }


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


class FiatPayment:

    def __init__(
        self,
        passthrough: Passthrough = None,
        payment: Payment = None,
    ):

        self.passthrough = passthrough
        self.payment = payment

    passthrough: Passthrough
    payment: Payment
