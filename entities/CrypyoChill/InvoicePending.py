from uuid import UUID
from datetime import datetime
from typing import List


class Invoiced:
    amount: float
    currency: str


class Amount:
    requested: Invoiced
    invoiced: Invoiced
    paid: Invoiced


class Transaction:
    id: UUID
    txid: str
    kind: str
    confirmations: int
    amount: float
    createdat: datetime
    currency: str
    url: str


class Invoice:
    id: UUID
    kind: str
    createdat: datetime
    profileid: UUID
    address: str
    lightning: None
    status: str
    expiresat: datetime
    network: str
    amount: Amount
    customfee: None
    minconfirmations: None
    zeroconfenabled: None
    notes: UUID
    passthrough: str
    transactions: List[Transaction]


class InvoicePending:

    def __init__(
        self,
        callbackid: UUID = None,
        callbackstatus: str = None,
        signature: str = None,
        invoice: Invoice = None,
    ):
        super().__init__(
            callback_id=callbackid, callback_status=callbackstatus, signature=signature
        )
        self.invoice = invoice

    def __json__(self):
        return {
            "callbackid": self.callbackid,
            "callbackstatus": self.callbackstatus,
            "signature": self.signature,
            "invoice": (self.invoice.to_dict() if self.invoice else None),
        }
