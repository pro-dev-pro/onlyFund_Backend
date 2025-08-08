from typing import List, Any

class Position:
    def __init__(self):
        self.positionCode: int = 0
        self.version: int = 0
        self.symbol: str = ''
        self.rate: float = 0
        self.fpl: float = 0
        self.convRate: int = 0
        self.bidOpen: float = 0
        self.askOpen: float = 0
        self.marginRate: float = 0
        self.margin: float = 0
        self.quantity: float = 0
        self.quantityNotional: float = 0
        self.openPrice: float = 0
        self.openPriceInstrumentCcy: float = 0
        self.fplInstrumentCcy: float = 0
        self.instrumentCurrency: str = ''

    def __json__(self):
        return {
            "positionCode": str(self.positionCode),
            "version": str(self.version),
            "symbol": self.symbol,
            "rate": str(self.rate),
            "fpl": str(self.flp),
            "convRate": str(self.convRate),
            "bidOpen": str(self.bidOpen),
            "askOpen": str(self.askOpen),
            "marginRate": str(self.marginRate),
            "margin": str(self.margin),
            "quantity": str(self.quantity),
            "quantityNotional": str(self.quantityNotional),
            "openPrice": str(self.openPrice),
            "openPriceInstrumentCcy": str(self.openPriceInstrumentCcy),
            "fplInstrumentCcy": str(self.fplInstrumentCcy),
            "instrumentCurrency": self.instrumentCurrency
        }
        
class Metrics:
    def __init__(
        self,
        account: str = None,
        version: int = None,
        equity: float = None,
        balance: float = None,
        availableBalance: float = None,
        availableFunds: float = None,
        credit: int = None,
        marginFree: float = None,
        openPL: float = None,
        totalPL: float = None,
        margin: float = None,
        openPositionsCount: int = None,
        openOrdersCount: int = None,
        positions: List[Position] = None,
        balances: List[Any] = None):
    
        account: str = account
        version: int = version
        equity: float = equity
        balance: float = balance
        availableBalance: float = availableBalance
        availableFunds: float = availableFunds
        credit: int = credit
        marginFree: float = marginFree
        openPL: float = openPL
        totalPL: float = totalPL
        margin: float = margin
        openPositionsCount: int = openPositionsCount
        openOrdersCount: int = openOrdersCount
        positions: List[Position] = positions
        balances: List[Any] = balances

    def __json__(self):
        return {
            "account": self.account,
            "version": str(self.version),
            "equity": str(self.equity),
            "balance": str(self.balance),
            "availableBalance": str(self.availableBalance),
            "availableFunds": str(self.availableFunds),
            "credit": str(self.credit),
            "marginFree": str(self.marginFree),
            "openPL": str(self.openPL),
            "totalPL": str(self.totalPL),
            "margin": str(self.margin),
            "openPositionsCount": str(self.openPositionsCount),
            "openOrdersCount": str(self.openOrdersCount),
            "positions": [position.__json__() for position in self.positions],
            "balances": [str(balance) for balance in self.balances]
        }
    
class MetricsDxt:

    def __init__(self,
                metrics: List[Metrics] = None):

        metrics: List[Metrics] = metrics