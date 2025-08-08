import datetime
from decimal import Decimal
import json
from typing import List

from flask import jsonify
from entities.MtAccounts.mtAccountStatistics import AccountSummary, TradingJournal
from entities.MtAccounts.MtStats import MtStats
from model.DxtAccounts.ordersDxt import OrdersDxt
from services.dxtrade.dxtradeapiService import DxTradeApiService

class DxtStatistics:

    def __init__(self, login, group, orders):
        self.login = login
        self.group = group
        self.orders: OrdersDxt = orders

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
        dxTradeApiService = DxTradeApiService()
        

        # Open trades
        filtered_trades_in = [
            trade
            for trade in self.orders
            if trade["status"] == "COMPLETED" and (trade["legs"][0]["positionEffect"] == "OPEN")
        ]

        # Closed Trades
        filtered_trades_out = [
            trade
            for trade in self.orders
            if trade["status"] == "COMPLETED" and (trade["legs"][0]["positionEffect"] == "CLOSE")
        ]

        for trade in filtered_trades_in:
            tradingJournal = TradingJournal()
            tradingJournal.ticket = trade["legs"][0]["positionCode"]
            tradingJournal.openDate = trade["transactionTime"]
            tradingJournal.closeDate = None
            tradingJournal.oprType = trade["side"]
            tradingJournal.volume = trade["legs"][0]["filledQuantity"]
            tradingJournal.symbol = trade["instrument"]
            tradingJournal.openPrice = trade["legs"][0]["averagePrice"]
            tradingJournal.closePrice = None
            tradingJournal.sl = 0
            tradingJournal.tp = 0
            tradingJournal.swap = 0
            tradingJournal.ticket = trade["legs"][0]["positionCode"]
            if trade["cashTransactions"][0]["type"] == "COMMISSION":
                tradingJournal.comm = trade["cashTransactions"][0]["value"]
            else:
                tradingJournal.comm = None
            tradingJournal.profit = 0
            tradingJournal.pips = None
            tradingJournal.duration = None
            tradingJournal.id = trade["legs"][0]["positionCode"]
            trade_in.insert(len(trade_in), tradingJournal)

        for trade in filtered_trades_out:
            tradingJournal = TradingJournal()

            tradingJournal.closeDate = trade["transactionTime"]
            tradingJournal.oprType = trade["side"]
            tradingJournal.volume = trade["legs"][0]["filledQuantity"]
            tradingJournal.symbol = trade["instrument"]
            tradingJournal.ticket = trade["legs"][0]["positionCode"]
            tradingJournal.closePrice = trade["legs"][0]["averagePrice"]
            tradingJournal.sl = 0
            tradingJournal.tp = 0
            tradingJournal.swap = 0
            if trade["cashTransactions"][0]["type"] == "SETTLEMENT":
                tradingJournal.profit = trade["cashTransactions"][0]["value"]
            else:
                tradingJournal.profit = 0
            tradingJournal.id = trade["legs"][0]["positionCode"]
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
            instrument = dxTradeApiService.getInstrument(trade["instrument"])
            json_string = json.loads(instrument)
            tradingJournal.pips = json_string.get("pipSize")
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

        format_string = "%Y-%m-%dT%H:%M:%S.%fZ"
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

#           datetime.datetime.fromtimestamp(int(trade["transactionTime"])).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
        dateList = [
            datetime.datetime.strptime(trade["transactionTime"], "%Y-%m-%dT%H:%M:%S.%fZ").timestamp()
            for trade in self.orders
            if trade["side"] == "BUY" or trade["side"] == "SELL"
        ]
        dates = sorted(list(set(dateList)), reverse=True)

        accountSummaryList = []
        filtered_trades_out = [
            trade
            for trade in self.orders
            if trade["legs"][0]["positionEffect"] == "CLOSE" and (trade["side"] == "BUY" or trade["side"] == "SELL")
        ]

        for date in dates:
            accountSummary = AccountSummary()
            daytrade = [
                trade
                for trade in filtered_trades_out
                if datetime.datetime.strptime(trade["transactionTime"], "%Y-%m-%dT%H:%M:%S.%fZ").timestamp() == date
            ]
            if len(daytrade) == 0:
                continue
            for elem in daytrade:
                accountSummary.lots += elem["legs"][0]["filledQuantity"]/10000
                accountSummary.oprDate = date
                accountSummary.trades += 1
                if elem["status"] != "CANCELED":
                    if elem["cashTransactions"][0]["type"] == "SETTLEMENT":
                        accountSummary.results += round(Decimal(elem["cashTransactions"][0]["value"]), 2)
                    else:
                        accountSummary.results += 0

            accountSummaryList.insert(
                len(accountSummaryList), accountSummary.__json__()
            )

        return accountSummaryList
