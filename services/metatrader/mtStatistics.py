import datetime
from decimal import Decimal
from typing import List
from entities.MtAccounts.mtAccountStatistics import AccountSummary, TradingJournal
from entities.MtAccounts.MtStats import MtStats


class MtStatistics:

    def __init__(self, login, group, trades):
        self.login = login
        self.group = group
        self.trades = trades

    def getCalculateStatistics(
        self, tradingJournalList: List[TradingJournal], account_size: Decimal
    ):

        lastBalance = 0  # account_props['balance']
        totalDayProfit = 0
        totalDayLoss = 0
        winingTrades = 0
        loosingTrades = 0
        totalTrades = 0
        totalLots = 0
        new_balance = 0
        averageProfit = 0
        averageLoss = 0
        winRatePorcentage = 0
        lossRatePorcentage = 0

        for tradingJournal in tradingJournalList:

            # tomar en cuenta todas independiente de las + o -
            if tradingJournal.profit > 0:
                totalDayProfit += (
                    tradingJournal.profit + tradingJournal.comm + tradingJournal.swap
                )
                winingTrades += 1
            elif tradingJournal.profit < 0:
                totalDayLoss += (
                    tradingJournal.profit + tradingJournal.comm + tradingJournal.swap
                )
                loosingTrades += 1
            totalLots += tradingJournal.volume

        # total trades
        totalTrades = winingTrades + loosingTrades
        # math of balance  sum a total profit and losses plus account size
        new_balance = round(
            Decimal(account_size) + (Decimal(totalDayProfit) + Decimal(totalDayLoss)), 2
        )

        # math of average profit
        if winingTrades == 0:
            averageProfit = 0
        else:
            averageProfit = round(totalDayProfit / winingTrades, 2)

        # math of average loss
        if loosingTrades == 0:
            averageLoss = 0
        else:
            averageLoss = round(totalDayLoss / loosingTrades, 2)

        if totalTrades != 0:
            # math of winRate porcentage
            winRatePorcentage = round((winingTrades / totalTrades) * 100, 2)
        else:
            winRatePorcentage = 0

        # math of lossRate porcentage
        lossRatePorcentage = 100 - winRatePorcentage

        deals = MtStats(
            round(lastBalance, 2),
            round(totalDayProfit, 2),
            round(totalDayLoss, 2),
            winingTrades,
            loosingTrades,
            totalTrades,
            round(new_balance, 2),
            round(totalLots, 2),
            averageProfit,
            averageLoss,
            winRatePorcentage,
            lossRatePorcentage,
        )
        return deals

        # Drawn Down
        # 1. Profit target
        # ProfiTarget =  account_size + (account_size * porcentage_target) == balance  pass

        # 2. Daily Drqw down
        # ddwn = balance_day - (balance_day * porcentaje_ddwm_pck) == equity - not pass

        # 3 overall draw down = account_size - (account_size * porcentaje_overall_pck ) == equity   disable account - not pass

    def getJournal(self):

        journal = []
        trade_in = []

        # Open trades
        filtered_trades_in = [
            trade
            for trade in self.trades
            if trade["Entry"] == 0 and (trade["Action"] == 0 or trade["Action"] == 1)
        ]

        # Closed Trades
        filtered_trades_out = [
            trade
            for trade in self.trades
            if trade["Entry"] == 1 and (trade["Action"] == 0 or trade["Action"] == 1)
        ]

        for trade in filtered_trades_in:
            tradingJournal = TradingJournal()
            tradingJournal.ticket = trade["PositionID"]
            tradingJournal.openDate = datetime.datetime.fromtimestamp(
                int(trade["Time"])
            ).strftime("%Y-%m-%d %H:%M:%S")
            tradingJournal.closeDate = None
            if trade["Action"] == 0:
                tradingJournal.oprType = "BUY"
            elif trade["Action"] == 1:
                tradingJournal.oprType = "SELL"
            tradingJournal.volume = trade["Volume"]
            tradingJournal.symbol = trade["Symbol"]
            tradingJournal.openPrice = trade["Price"]
            tradingJournal.closePrice = None
            tradingJournal.tp = trade["PriceTP"]
            tradingJournal.sl = trade["PriceSL"]
            tradingJournal.swap = None
            tradingJournal.ticket = None
            tradingJournal.comm = trade["Commission"]
            tradingJournal.profit = None
            tradingJournal.pips = None
            tradingJournal.duration = None
            tradingJournal.id = trade["PositionID"]
            trade_in.insert(len(trade_in), tradingJournal)

        for trade in filtered_trades_out:
            tradingJournal = TradingJournal()

            tradingJournal.closeDate = datetime.datetime.fromtimestamp(
                int(trade["Time"])
            ).strftime("%Y-%m-%d %H:%M:%S")
            if trade["Action"] == 0:
                tradingJournal.oprType = "BUY"
            elif trade["Action"] == 1:
                tradingJournal.oprType = "SELL"
            tradingJournal.volume = trade["Volume"]
            tradingJournal.symbol = trade["Symbol"]
            tradingJournal.ticket = trade["PositionID"]
            tradingJournal.closePrice = float(trade["Price"])
            tradingJournal.sl = trade["PriceSL"]
            tradingJournal.tp = trade["PriceTP"]
            tradingJournal.swap = trade["Storage"]
            tradingJournal.profit = trade["Profit"]
            tradingJournal.id = trade["PositionID"]
            openDate = self.getOpenDate(trade_in, tradingJournal)
            openPrice = self.getOpenPrice(trade_in, tradingJournal)
            oprType = self.getOprType(trade_in, tradingJournal)
            tp = self.getTp(trade_in, tradingJournal)
            comm = self.getCommission(trade_in, tradingJournal)

            if openDate is None:
                tradingJournal.openDate = tradingJournal.closeDate
            else:
                tradingJournal.openDate = openDate
            tradingJournal.openPrice = openPrice
            tradingJournal.tp = tp
            tradingJournal.oprType = oprType
            tradingJournal.comm = comm
            tradingJournal.pips = round(
                self.getPips(
                    tradingJournal.openPrice,
                    tradingJournal.closePrice,
                    trade["Digits"] - 1,
                ),
                2,
            )
            tradingJournal.duration = self.getDuration(
                tradingJournal.openDate, tradingJournal.closeDate
            )
            journal.insert(len(journal), tradingJournal)

        # journal.sort(key=lambda dato: dato.id, reverse=True)
        return journal

    def getCommission(self, list: [], tradingJournal: TradingJournal):  # type: ignore
        for trading_journal in list:
            if trading_journal.id == tradingJournal.id:
                return float(trading_journal.comm)

    def getOprType(self, list: [], tradingJournal: TradingJournal):  # type: ignore
        for trading_journal in list:
            if trading_journal.id == tradingJournal.id:
                return trading_journal.oprType

    def getOpenDate(self, list: [], tradingJournal: TradingJournal):  # type: ignore
        for trading_journal in list:
            if trading_journal.id == tradingJournal.id:
                return trading_journal.openDate

    def getOpenPrice(self, list: [], tradingJournal: TradingJournal):  # type: ignore
        for trading_journal in list:
            if trading_journal.id == tradingJournal.id:
                return float(trading_journal.openPrice)

    def getTp(self, list: [], tradingJournal: TradingJournal):  # type: ignore
        for trading_journal in list:
            if trading_journal.id == tradingJournal.id:
                return float(trading_journal.tp)

    def getPips(self, openPrice: Decimal, closePrice: Decimal, digits: int):
        diff = closePrice - openPrice
        pips = abs(diff) * 10**digits
        return float(pips)

    def getDuration(self, open: datetime, close: datetime):

        format_string = "%Y-%m-%d %H:%M:%S"
        openDat = datetime.datetime.strptime(open, format_string)
        closeDat = datetime.datetime.strptime(close, format_string)
        diff = closeDat - openDat

        hours = diff.total_seconds() // 3600

        return f"{hours}H"

    def getLots(
        self, volume: Decimal, digitscurrency: Decimal, contract: Decimal, digits: int
    ):
        return contract**digitscurrency / volume**digits

    def getclosedTradeSummary(self):
        # Closed Trades
        dates = []

        dateList = [
            datetime.datetime.fromtimestamp(int(trade["Time"])).strftime("%Y-%m-%d")
            for trade in self.trades
            if trade["Action"] != 2
        ]
        dates = sorted(list(set(dateList)), reverse=True)

        accountSummaryList = []
        filtered_trades_out = [
            trade
            for trade in self.trades
            if trade["Entry"] == 1 and (trade["Action"] == 0 or trade["Action"] == 1)
        ]

        for date in dates:
            accountSummary = AccountSummary()
            daytrade = [
                trade
                for trade in filtered_trades_out
                if datetime.datetime.fromtimestamp(int(trade["Time"])).strftime(
                    "%Y-%m-%d"
                )
                == date
            ]
            if len(daytrade) == 0:
                continue
            for elem in daytrade:
                accountSummary.lots += elem["Volume"]/10000
                accountSummary.oprDate = date
                accountSummary.trades += 1
                accountSummary.results += round(Decimal(elem["Profit"]), 2)

            accountSummaryList.insert(
                len(accountSummaryList), accountSummary.__json__()
            )

        return accountSummaryList
