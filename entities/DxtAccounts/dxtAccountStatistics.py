from datetime import datetime
from decimal import Decimal
from typing import List


class DxtAccountStatistics:
    def __init__(self):
        self.status: str
        self.firstTradeDate: Decimal = 0
        self.accountSize: Decimal = 0
        self.balance: Decimal = 0   
        self.tradesPlaced: int
        self.server: str
        self.profitTarget: ProfitTarget = ProfitTarget()  # type: ignore
        self.maxDailyLoss: MaxDailyLoss = MaxDailyLoss()  # type: ignore
        self.maxLoss: MaxLoss = MaxLoss()  # type: ignore
        self.rates: Rates = Rates()  # type: ignore
        self.orderTypeSummary: OrderTypeSummary = OrderTypeSummary()  # type: ignore
        self.accountSummary: List[AccountSummary]
        self.tradingJournal: List[TradingJournal]
        self.balanceEquity: BalanceEquity = BalanceEquity()

    def __json__(self):
        return {
            "status": self.status,
            "firstTradeDate": self.firstTradeDate,
            "accountSize": self.accountSize,
            "balance": self.balance,
            "tradesPlaced": self.tradesPlaced,
            "server": self.server,
            "profitTarget": self.profitTarget,
            "maxDailyLoss": self.maxDailyLoss,
            "maxLoss": self.maxLoss,
            "rates": self.rates,
            "orderTypeSummary": self.orderTypeSummary,
            "accountSummary": self.accountSummary,
            "tradingJournal": self.tradingJournal,
            "balanceEquity": self.balanceEquity
        }


class ProfitTarget:
    def __init__(self):
        self.top: Decimal = 0
        self.buttom: Decimal = 0
        self.percentage: Decimal = 0
        self.challenge_percentage : Decimal = 0
        self.isBreached: bool = False

    def __json__(self):
        return {
            "top": self.top,
            "buttom": self.buttom,
            "percentage": self.percentage,
            "challenge_percentage" : self.challenge_percentage,
            "isBreached": self.isBreached,
        }


class MaxDailyLoss:
    def __init__(self):
        self.top: Decimal = 0
        self.buttom: Decimal = 0
        self.percentage: Decimal = 0
        self.challenge_percentage : Decimal = 0
        self.isBreached: bool = False

    def __json__(self):
        return {
            "top": self.top,
            "buttom": self.buttom,
            "percentage": self.percentage,
            "challenge_percentage" : self.challenge_percentage,
            "isBreached": self.isBreached,
        }


class MaxLoss:
    def __init__(self):
        self.top: Decimal = 0
        self.buttom: Decimal = 0
        self.percentage: Decimal = 0
        self.challenge_percentage : Decimal = 0
        self.isBreached: bool = False

    def __json__(self):
        return {
            "top": self.top,
            "buttom": self.buttom,
            "percentage": self.percentage,
            "challenge_percentage" : self.challenge_percentage,
            "isBreached": self.isBreached,
        }


class AccountSummary:
    def __init__(self):
        self.oprDate: datetime
        self.trades: int = 0
        self.lots: Decimal = 0
        self.results: Decimal = 0
        

    def __json__(self):
        return {
            "oprDate": self.oprDate,
            "trades": self.trades,
            "lots": self.lots,
            "results": self.results,
            
        }


class Rates:
    def __init__(self):
        self.winRate: Decimal = 0
        self.lossRate: Decimal = 0
        self.winpercentage: Decimal = 0
        self.losspercentage: Decimal = 0

    def __json__(self):
        return {
            "winRate": self.winRate,
            "lossRate": self.lossRate,
            "winpercentage": self.winpercentage,
            "losspercentage": self.losspercentage,
        }


class OrderTypeSummary:
    def __init__(self):
        self.buy: Decimal = 0
        self.sell: Decimal = 0
        self.buypercentage: Decimal = 0
        self.sellpercentage: Decimal = 0

    def __json__(self):
        return {
            "buy": self.buy,
            "sell": self.sell,
            "buypercentage": self.buypercentage,
            "sellpercentage": self.sellpercentage,
        }


class TradingJournal:
    def __init__(self):
        self.id: int
        self.ticket: Decimal = 0
        self.openDate: datetime
        self.closeDate: datetime
        self.oprType: str
        self.volume: Decimal = 0
        self.symbol: str
        self.openPrice: Decimal = 0
        self.closePrice: Decimal = 0
        self.sl: Decimal = 0
        self.tp: Decimal = 0
        self.swap: Decimal = 0
        self.comm: Decimal = 0
        self.profit: Decimal = 0
        self.pips: Decimal = 0
        self.duration: str = ""

    def __json__(self):
        return {
            "ticket": self.ticket,
            "openDate": self.openDate,
            "closeDate": self.closeDate,
            "oprType": self.oprType,
            "volume": self.volume,
            "symbol": self.symbol,
            "openPrice": self.openPrice,
            "closePrice": self.closePrice,
            "sl": self.sl,
            "tp": self.tp,
            "swap": self.swap,
            "comm": self.comm,
            "profit": self.profit,
            "pips": self.pips,
            "duration": self.duration,
        }


class BalanceEquity:
    def __init__(self):
        self.min_equity: [float] = []  # type: ignore
        self.max_equity: [float] = []  # type: ignore
        self.balance: [float] = []  # type: ignore
        self.minCloseDate: str = ""
        self.maxCloseDate: str = ""

    def __json__(self):
        return {
            "min_equity": self.min_equity,
            "max_equity": self.max_equity,
            "balance": self.balance,
            "minCloseDate": self.minCloseDate,
            "maxCloseDat": self.maxCloseDate,
        }
