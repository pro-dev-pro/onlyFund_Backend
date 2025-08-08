import json


class Passthrough:
    userid: str

class Invoice:
    def __init__(
        self,
        amount: int,
        currency: str,
        kind: str,
        notes:str,
        profile_id: int,
        passthrough: Passthrough,
    ):
        self,
        self.amount = amount
        self.currency = currency
        self.kind = kind
        self.notes = notes
        self.profile_id = profile_id
        self.passthrough = json.loads(passthrough)

    amount: int
    currency: str
    kind: str
    profile_id: int
    notes: str
    passthrough: Passthrough
