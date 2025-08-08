
from datetime import datetime
from decimal import Decimal


class MtAccountBroker:

    def __init__(self):

        self.login: int
        self.currencyDigits: int
        self.balance: Decimal
        self.credit: Decimal
        self.margin: Decimal
        self.marginFree: Decimal
        self.marginLevel: Decimal
        self.marginLeverage: int
        self.profit: Decimal
        self.storage: Decimal
        self.commission: Decimal
        self.floating: Decimal
        self.equity: Decimal
        self.soActivation: Decimal
        self.soTime: Decimal
        self.soLevel: Decimal
        self.soEquity: Decimal
        self.soMargin: Decimal
        self.blockedCommission: Decimal
        self.blockedProfit: Decimal
        self.marginInitial: Decimal
        self.marginMaintenance: Decimal
        self.assets: Decimal
        self.liabilities: Decimal

    def __json__(self):
        return {
            "login": str(self.login),
            "currencyDigits": str(self.currencyDigits),
            "balance": str(self.balance),
            "credit": str(self.credit),
            "margin": str(self.margin),
            "marginFree": str(self.marginFree),
            "marginLevel": str(self.marginLevel),
            "marginLeverage": str(self.marginLeverage),
            "profit": str(self.profit),
            "storage": str(self.storage),
            "commission": str(self.commission),
            "floating": str(self.floating),
            "equity": str(self.equity),
            "soActivation": str(self.soActivation),
            "soTime": str(self.soTime),
            "soLevel": str(self.soLevel),
            "soEquity": str(self.soEquity),
            "soMargin": str(self.soMargin),
            "blockedCommission": str(self.blockedCommission),
            "blockedProfit": str(self.blockedProfit),
            "marginInitial": str(self.marginInitial),
            "marginMaintenance": str(self.marginMaintenance),
            "assets": str(self.assets),
            "liabilities": str(self.liabilities)
        }
