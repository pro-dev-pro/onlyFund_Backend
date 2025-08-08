import json
from uuid import UUID
from typing import List


class Passthrough:
    userid: str


class Recipient:
    amount: str
    currency: str
    address: str
    notes: str


class Payload:
    def __init__(
        self,
        profile_id: str,
        passthrough: Passthrough,
        reference_id: str,
        recipients: List[Recipient],
    ):
        self,
        self.profile_id = profile_id
        self.passthrough = json.loads(passthrough)
        self.reference_id = reference_id
        self.recipients = json.loads(recipients)

    profile_id: str
    passthrough: Passthrough
    reference_id: str
    recipients: List[Recipient]
