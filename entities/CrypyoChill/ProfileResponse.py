from dataclasses import dataclass
from typing import Optional, List


class AcceptanceRange:
    positivedifference: str
    negativedifference: str


class Currency:
    kind: str
    network: str
    walletid: str
    customfee: None
    minconfirmations: int
    zeroconfmaxamount: Optional[str] = None


class ReserveWallet:
    kind: str
    network: str
    walletid: str


class ProfileResponse:
    def __init__(
        self,
        id=None,
        account=None,
        account_id=None,
        name=None,
        invoice_expiration=None,
        addresses_expiration=None,
        allow_smart_contract_payouts=None,
        stablecoin_precision=None,
        currencies=None,
        reserve_wallet=None,
        acceptance_range=None,
        notification_email=None,
        notification_email_kinds=None,
        callback_url=None,
        onramper_api_key=None,
    ):
        self.id = id
        self.account = account
        self.account_id = account_id
        self.name = name
        self.invoice_expiration = invoice_expiration
        self.addresses_expiration = addresses_expiration
        self.allow_smart_contract_payouts = allow_smart_contract_payouts
        self.stablecoin_precision = stablecoin_precision
        self.currencies = currencies
        self.reserve_wallet = reserve_wallet
        self.acceptance_range = acceptance_range
        self.notification_email = notification_email
        self.notification_email_kinds = notification_email_kinds
        self.callback_url = callback_url
        self.onramper_api_key = onramper_api_key

    id: str
    account: str
    account_id: str
    name: str
    invoice_expiration: int
    addresses_expiration: int
    allow_smartcontract_payouts: bool
    stablecoin_precision: int
    currencies: List[Currency]
    reserve_wallet: ReserveWallet
    acceptance_range: AcceptanceRange
    notification_email: None
    notification_email_kinds: List[str]
    callback_url: str
    onramper_api_key: str


    
