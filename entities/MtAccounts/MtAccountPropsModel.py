

from decimal import Decimal


class MtAccountPropsModel:

    def __init__(self):
        self.login: int
        self.currencyDigits: Decimal
        self.balance: Decimal
        self.credit: int
        self.margin: int
        self.marginFree: Decimal
        self.marginLevel: int
        self.marginLeverage: int
        self.profit: int
        self.storage: int
        self.commission: int
        self.floating: int
        self.equity: Decimal
        self.soActivation: int
        self.soTime: int
        self.soLevel: int
        self.soEquity: int
        self.soMargin: int
        self.blockedCommission: int
        self.blockedProfit: Decimal
        self.marginInitial: int
        self.marginMaintenance: int
        self.assets: int
        self.liabilities: int

    def __json__(self):
        return {
            "login": self.login,
            "currencyDigits": self.currencyDigits,
            "balance": self.balance,
            "credit": self.credit,
            "margin": self.margin,
            "marginFree": self.marginFree,
            "marginLevel": self.marginLevel,
            "marginLeverage": self.marginLeverage,
            "profit": self.profit,
            "storage": self.storage,
            "commission": self.commission,
            "floating": self.floating,
            "equity": self.equity,
            "soActivation": self.soActivation,
            "soTime": self.soTime,
            "soLevel": self.soLevel,
            "soEquity": self.soEquity,
            "soMargin": self.soMargin,
            "blockedCommission": self.blockedCommission,
            "blockedProfit": self.blockedProfit,
            "marginInitial": self.marginInitial,
            "marginMaintenance": self.marginMaintenance,
            "assets": self.assets,
            "liabilities": self.liabilities
        }
