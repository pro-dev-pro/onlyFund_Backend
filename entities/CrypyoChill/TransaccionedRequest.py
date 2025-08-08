from uuid import UUID
from datetime import datetime
from typing import List


class Invoiced:
    amount: str
    currency: str


class Paid:
    amount: float
    currency: str


class Amount:
    requested: Invoiced
    invoiced: Invoiced
    paid: Paid


class Transactions:
    id: UUID
    txid: str
    kind: str
    confirmations: int
    amount: float
    created_at: datetime
    currency: str
    url: str


class Invoice:
    id: UUID
    kind: str
    created_at: datetime
    profile_id: UUID
    address: str
    lightning: None
    status: str
    expires_at: datetime
    network: str
    amount: Amount
    custom_fee: None
    min_confirmations: None
    zero_conf_enabled: None
    notes: UUID
    passthrough: str
    transactions: List[Transactions]


class Transsacioned:

    def __init__(
        self,
        callback_id: UUID = None,
        callback_status: str = None,
        signature: str = None,
        invoice: Invoice = None,
    ):
        self.callback_id: str = callback_id
        self.callback_status: str = callback_status
        self.signature: str = signature
        self.invoice: Invoice = invoice

    callback_id: UUID
    callback_status: str
    signature: str
    invoice: Invoice

    def __json__(self):
        return {
            "callback_id": self.callback_id,
            "callback_status": self.callback_status,
            "signature": self.signature,
            "invoice": self.invoice,
        }


class Passthrough:

    def __init__(
        self,
        first_name: str = None,
        last_name: str = None,
        email: str = None,
        total: float = None,
        tax: float = None,
        discount: float = None,
        unitPrice: float = None,
        item: str = None,
        couponCode: str = None,
        affiliateCode: str = None,
        addons: str = None,
        userId: str = None,
        membershipId: str = None,
        priceRateId: str = None,
    ):

        self.first_name: str = first_name
        self.last_name: str = last_name
        self.email: str = email
        self.total: float = total
        self.tax: float = tax
        self.discount: float = discount
        self.unitPrice: float = unitPrice
        self.item: str = item
        self.couponCode: str = couponCode
        self.affiliateCode: str = affiliateCode
        self.addons: str = addons
        self.userId: str = userId
        self.membershipId: str = membershipId
        self.priceRateId: str = priceRateId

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
    membershipId: str = ""
    priceRateId: str = ""
