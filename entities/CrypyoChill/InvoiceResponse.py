from datetime import datetime
import json
from typing import List


class Invoiced:
    amount: str
    currency: str


class Amount:
    requested: Invoiced
    invoiced: Invoiced
    paid: Invoiced


class Transaction:
    id: str
    kind: str
    txid: str
    confirmations: int
    amount: str
    created_at: datetime


class InvoiceResponse:
    def __init__(
        self,
        id: str,
        kind: str,
        created_at: datetime,
        profile_id: str,
        address: str,
        lightning: None,
        expires_at: datetime,
        network: str,
        status: str,
        amount: Amount,
        custom_fee: None,
        min_confirmations: None,
        zero_conf_enabled: None,
        notes: None,
        passthrough: str,
        transactions: List[Transaction],
    ):
        self.id = id
        self.kind = kind
        self.created_at = created_at
        self.profile_id = profile_id
        self.address = address
        self.lightning = lightning
        self.network = network
        self.status = status
        self.expires_at = expires_at
        self.amount = amount
        self.custom_fee = custom_fee
        self.min_confirmations = min_confirmations
        self.zero_conf_enabled = zero_conf_enabled
        self.notes = notes
        self.passthrough = passthrough
        self.transactions = transactions

    id: str
    kind: str
    created_at: datetime
    profile_id: str
    address: str
    lightning: None
    expires_at: datetime
    network: str
    status: str
    amount: Amount
    custom_fee: None
    min_confirmations: None
    zero_conf_enabled: None
    notes: None
    passthrough: str
    transactions: List[Transaction]

    def __json__(self):
        return {
            "id": self.id,
            "kind": self.kind,
            "created_at": self.created_at,
            "profile_id": self.profile_id,
            "address": self.address,
            "lightning": self.lightning,
            "network": self.network,
            "status": self.status,
            "amount": json.loads(json.dumps(self.amount)),
            "custom_fee": self.custom_fee,
            "min_confirmations": self.min_confirmations,
            "zero_conf_enabled": self.zero_conf_enabled,
            "notes": self.notes,
            "passthrough": json.loads(json.dumps(self.passthrough)),
            "transactions": [],
        }
