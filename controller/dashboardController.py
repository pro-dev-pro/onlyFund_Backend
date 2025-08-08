from decimal import Decimal
import json
from flask import make_response, request, jsonify
from flask_restful import Resource
from sqlalchemy import Date, func
from entities.CrypyoChill.Payload import Payload
from entities.MtAccounts.LoginInfo import LoginInfo

from model.Memberships.phases import Phases
from model.MtAccounts.mtAccounts import MtAccounts
from entities.MtAccounts.mtAccountStatistics import (
    BalanceEquity,
    MtAccountStatistics,
    ProfitTarget,
    MaxDailyLoss,
    MaxLoss,
    Rates,
    OrderTypeSummary,
    TradingJournal,
)
from handlers.AppAuth import requires_auth, requires_scope
from repositories.Brokers.BrokerRepository import BrokerRepository
from repositories.Memberships.PhasesRepository import PhasesRepository
from repositories.MtAccounts.BalanceEquityRepository import BalanceEquityRepository
from repositories.MtAccounts.MtAccountRepository import MtAccountRepository
from services.metatrader.mtStatistics import MtStatistics
from services.metatrader.metatraderapiService import MetatraderApiService
import pandas as pd
from datetime import datetime, timedelta, timezone
from redis import Redis
from dotenv import load_dotenv
import os
import sys

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


from services.paymentHub.payments import Payments


class DashboardController(Resource):

    def get(self):
        id = request.args.get("id")
        qr = request.args.get("qr")
        coins = request.args.get("coins")

        if coins is not None:
            payment = Payments()
            result = payment.getCoins()
            return jsonify(result)
        
        if id is not None and qr is not None:
            payment = Payments()
            result = payment.getInvoiceQr( id)
            response = make_response(result)
            response.headers["Content-Type"] = "image/svg+xml"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.pdf" % "qr.svg"
            )
            return response
        if id is not None:
            payment = Payments()
            result = payment.getInvoice( id)
            return jsonify(json.loads(result))

        if requires_scope("client:dashboard"):
            return jsonify({"rol_type": format("client")})
        if requires_scope("admin:dashboard"):
            return jsonify({"rol_type": format("admin")})
        if requires_scope("support:dashboard"):
            return jsonify({"rol_type": format("support")})

    def post(self):
        payment = Payments()
        data = request.get_json()
        # payload = Payload(**data)
        result = payment.make_payment(data)
        return jsonify(json.loads(result))


class MetricsController(Resource):

    def get(self):

        brokerRepository = BrokerRepository()
        mtAccountRepository = MtAccountRepository()
        phasesRepository = PhasesRepository()
        redis_client = Redis(
            host=os.getenv("REDIS_SERVER"),
            port=os.getenv("REDIS_PORT"),
            username=os.getenv("REDIS_USER"),
            password=os.getenv("REDIS_PASSWORD"),
            decode_responses=True,
        )
        loginInfo = request.args.get("loginInfo")
        if loginInfo is not None:
            hash_data = redis_client.hgetall(request.args.get("login"))
            loginInfo = LoginInfo(**hash_data)
            json_obj_string = json.dumps(loginInfo.__json__())
            return jsonify(json.loads(json_obj_string))

        metatraderApiService = MetatraderApiService()
        hash_data = redis_client.hgetall(request.args.get("login"))
        loginInfo = LoginInfo(**hash_data)

        brokerId = brokerRepository.getBrokerDefault()
        date_format = "%Y-%m-%d %H:%M:%S"
        fromdate = datetime.strptime(loginInfo.Initial_date, "%Y-%m-%d") + timedelta(
            hours=0
        )
        fromdate = fromdate.strftime(date_format)
        utc_timezone = timezone(timedelta(hours=int(os.getenv("TMZ"))))
        todate = datetime.now().astimezone(utc_timezone)
        todate = todate.strftime(date_format)

        deals_result = metatraderApiService.getDealsbyLogin(
            request.args.get("login"),
            fromdate,
            todate,
            brokerId.id,
        )

        if deals_result != None and len(deals_result) > 1:

            hash_data = redis_client.hgetall(request.args.get("login"))
            loginInfo = LoginInfo(**hash_data)
            mtAccounts: MtAccounts = mtAccountRepository.getMtAccountbyLogin(
                request.args.get("login")
            )
            phase: Phases = phasesRepository.getPhasebyId(loginInfo.Phase_Id)

            account_size = loginInfo.Account_size
            statistic = MtStatistics(request.args.get("login"), "", deals_result)

            result_journal = statistic.getJournal()

            result_statistic = statistic.getCalculateStatistics(
                result_journal, account_size
            )

            profitTarget = ProfitTarget()

            profit_balance = Decimal(account_size)

            profitTarget.top = round(
                (profit_balance * (Decimal(phase.profit_target) / 100)), 2
            )
            profitTarget.buttom = round(
                Decimal(loginInfo.Equity) - Decimal(profit_balance), 2
            )
            profitTarget.challenge_percentage = round(Decimal(loginInfo.Profit_target), 2)

            if profitTarget.buttom < 0:
                profitTarget.buttom = 0

            profitTarget.percentage = round(Decimal(loginInfo.Profit_target_perc), 2)
            profitTarget.isBreached = False

            maxDailyLoss = MaxDailyLoss()

            maxDailyLoss.top = Decimal(loginInfo.Balance_top) -  round(
                Decimal(loginInfo.Balance_top)
                - (Decimal(loginInfo.Balance_top) * (Decimal(phase.daily_max_loss) / 100)),
                2,
            )
            
            maxDailyLoss.buttom = round(Decimal(loginInfo.Balance_top)) - round(Decimal(loginInfo.Equity), 2) 
            maxDailyLoss.percentage = round(Decimal(loginInfo.Daily_draw_down_perc), 2)
            maxDailyLoss.challenge_percentage = round(Decimal(loginInfo.Daily_draw_down), 2)
            maxDailyLoss.isBreached = False

            maxLoss = MaxLoss()
            maxLoss.buttom = profit_balance - round(Decimal(loginInfo.Equity), 2) 

            maxLoss.top = Decimal(profit_balance) -  round(
                Decimal(profit_balance)
                - (Decimal(profit_balance) * (Decimal(phase.overal_max_loss) / 100)),
                2,
            )

            maxLoss.percentage = round(Decimal(loginInfo.Overall_draw_down_perc), 2)
            maxLoss.challenge_percentage = round(Decimal(loginInfo.Overall_draw_down), 2)
            maxLoss.isBreached = False

            rates = Rates()
            rates.winRate = round(result_statistic.winingTrades, 2)
            rates.lossRate = round(result_statistic.loosingTrades, 2)
            rates.winpercentage = round(result_statistic.winRatePorcentage, 2)
            rates.losspercentage = round(result_statistic.lossRatePorcentage, 2)

            accountSummaryList = []
            accountSummaryList = statistic.getclosedTradeSummary()

            # max_daily_profit = max(obj.results for obj in accountSummaryList)
            # daily_profit_consistency = (
            #    (loginInfo.Balance_top - loginInfo.Account_size) % 50
            # )
            #
            # if daily_profit_consistency<max_daily_profit:
            #    "You're not elegible for withdrawl"
            # else:
            #    "You're elegible for withdrawl"
            #
            # if (loginInfo.Balance_top - loginInfo.Account_size) < 0:
            #    "You're not elegible for withdrawl"

            orderTypeSummary = OrderTypeSummary()
            orderTypeSummary.buypercentage = round(
                result_statistic.winRatePorcentage, 2
            )
            orderTypeSummary.sellpercentage = round(
                result_statistic.lossRatePorcentage, 2
            )

            tradingJournal = TradingJournal()
            tradingJournalList = []
            for journal in result_journal:

                if journal.oprType == "BUY":
                    orderTypeSummary.buy += 1
                if journal.oprType == "SELL":
                    orderTypeSummary.sell += 1

                tradingJournal.id = 1
                tradingJournal.ticket = journal.ticket
                tradingJournal.openDate = journal.openDate
                tradingJournal.closeDate = journal.closeDate
                tradingJournal.oprType = journal.oprType
                tradingJournal.symbol = journal.symbol
                tradingJournal.volume = journal.volume/10000
                tradingJournal.openPrice = round(journal.openPrice, 2)
                tradingJournal.closePrice = round(journal.closePrice, 2)
                tradingJournal.sl = round(journal.sl, 2)
                tradingJournal.tp = round(journal.tp, 2)
                tradingJournal.swap = journal.swap
                tradingJournal.comm = journal.comm
                tradingJournal.profit = round(journal.profit, 2)
                tradingJournal.pips = journal.pips
                tradingJournal.duration = journal.duration

                tradingJournalList.insert(
                    len(tradingJournalList), tradingJournal.__json__()
                )

            balanceEquityRepository = BalanceEquityRepository()
            list = balanceEquityRepository.getBalancEquitys(request.args.get("login"))

            min_equity = [min["min_Equity"] for min in list]
            max_equity = [max["max_Equity"] for max in list]
            balance = [bal["balance"] for bal in list]
            dates = [dat["createdAt"] for dat in list]

            min_equity.append(loginInfo.Min_Equity)
            max_equity.append(loginInfo.Max_Equity)
            balance.append(loginInfo.Balance_top)
            dates.append(datetime.now().strftime("%Y-%m-%d"))

            minCloseDate = loginInfo.Initial_date
            maxCloseDate = max(dates)

            balanceEquity = BalanceEquity()
            balanceEquity.balance = balance
            balanceEquity.min_equity = min_equity
            balanceEquity.max_equity = max_equity
            balanceEquity.minCloseDate = minCloseDate
            balanceEquity.maxCloseDate = maxCloseDate

            dashboard = MtAccountStatistics()
            dashboard.server = brokerId.brokerName
            dashboard.firstTradeDate = loginInfo.Initial_date
            dashboard.status = phase.title
            dashboard.accountSize = round(Decimal(loginInfo.Account_size), 2)
            dashboard.balance = round(Decimal(loginInfo.Balance_top), 2)
            dashboard.tradesPlaced = result_statistic.totalTrades
            dashboard.profitTarget = profitTarget.__json__()
            dashboard.maxDailyLoss = maxDailyLoss.__json__()
            dashboard.maxLoss = maxLoss.__json__()
            dashboard.rates = rates.__json__()
            dashboard.orderTypeSummary = orderTypeSummary.__json__()
            dashboard.accountSummary = accountSummaryList
            dashboard.tradingJournal = tradingJournalList
            dashboard.balanceEquity = balanceEquity.__json__()

            json_obj_string = json.dumps(dashboard.__json__(), cls=DecimalEncoder)
            result = json.loads(json_obj_string)
            return jsonify(result)
        else:
            hash_data = redis_client.hgetall(request.args.get("login"))
            loginInfo = LoginInfo(**hash_data)
            broker = brokerRepository.getBrokerDefault()
            mtAccounts: MtAccounts = mtAccountRepository.getMtAccountsbyUsername(
                int(request.args.get("login")), request.args.get("username")
            )
            phase: Phases = phasesRepository.getPhasebyId(loginInfo.Phase_Id)

            dashboard = MtAccountStatistics()
            dashboard.server = broker.brokerName
            dashboard.firstTradeDate = loginInfo.Initial_date
            dashboard.status = phase.title
            dashboard.accountSize = round(mtAccounts.initial_balance, 2)
            dashboard.balance = round(mtAccounts.initial_balance, 2)
            dashboard.tradesPlaced = 0
            dashboard.profitTarget = ProfitTarget().__json__()
            dashboard.maxDailyLoss = MaxDailyLoss().__json__()
            dashboard.maxLoss = MaxLoss().__json__()
            dashboard.rates = Rates().__json__()
            dashboard.orderTypeSummary = OrderTypeSummary().__json__()
            dashboard.accountSummary = []
            dashboard.tradingJournal = []
            dashboard.balanceEquity = BalanceEquity().__json__()

            json_obj_string = json.dumps(dashboard.__json__(), cls=DecimalEncoder)
            result = json.loads(json_obj_string)
            return jsonify(result)


class DecimalEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, Decimal):
            return str(o)
        return json.JSONEncoder.default(self, o)
