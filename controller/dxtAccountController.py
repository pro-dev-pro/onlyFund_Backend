# dxtAccountContmtAccountler.py
import datetime
from decimal import Decimal
import json
import os
from flask import request, jsonify
from flask_restful import Resource
from redis import Redis
from sqlalchemy import func
from controller.dashboardController import DecimalEncoder
from entities.MtAccounts.LoginInfo import LoginInfo
from entities.MtAccounts.mtAccountStatistics import BalanceEquity
from model.DxtAccounts.dxtAccounts import DxtAccounts
from model.Memberships.phases import Phases
from repositories.Brokers.BrokerRepository import BrokerRepository
from repositories.DxtAccounts.DxtAccountRepository import DxtAccountRepository
from repositories.Memberships.PhasesRepository import PhasesRepository
from repositories.MtAccounts.BalanceEquityRepository import BalanceEquityRepository
from services.dxtrade.dxtStatistics import DxtStatistics
from services.dxtrade.dxtradeapiService import DxTradeApiService
from model.DxtAccounts.metricsDxt import MetricsDxt
from model.DxtAccounts.ordersDxt import OrdersDxt
from entities.DxtAccounts.dxtAccountStatistics import DxtAccountStatistics, MaxDailyLoss, MaxLoss, OrderTypeSummary, ProfitTarget, Rates, TradingJournal

class DxtAccountController(Resource):

    def get(self):

        user = request.args.get("user")
        accountCode = request.args.get("accountCode")
        metrics = request.args.get("metrics")
        instrument = request.args.get("instrument")

        if user is not None:
            dxTradeApiService = DxTradeApiService()
            result = dxTradeApiService.getDxtUser(user)
            jsonString = json.loads(result)
            return jsonify(jsonString)
        
        if accountCode is not None and metrics is None:
            dxTradeApiService = DxTradeApiService()
            result = dxTradeApiService.getDxtAccount(accountCode)
            jsonString = json.loads(result)
            return jsonify(jsonString)
        
        if instrument is not None:
            dxTradeApiService = DxTradeApiService()
            result = dxTradeApiService.getInstrument(instrument)
            jsonString = json.loads(result)
            return jsonify(jsonString)
        
        if accountCode is not None and metrics is not None:

            brokerRepository = BrokerRepository()
            # dxtAccountRepository = DxtAccountRepository()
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
                hash_data = redis_client.hgetall(accountCode)
                loginInfo = LoginInfo(**hash_data)
                json_obj_string = json.dumps(loginInfo.__json__())
                return jsonify(json.loads(json_obj_string))

            dxTradeApiService = DxTradeApiService()
            hash_data = redis_client.hgetall(accountCode)
            loginInfo = LoginInfo(**hash_data)

            brokerId = brokerRepository.getBrokerDefault()

            deals_result = dxTradeApiService.getDxtAccountOrders(accountCode)['orders']
            # ordersDxt = OrdersDxt(**deals_result)
            # for order in deals_result['orders']:
            #     print(order)

            if deals_result != None and len(deals_result) > 1:

                hash_data = redis_client.hgetall(10089)  #accountCode
                loginInfo = LoginInfo(**hash_data)
                dxtAccounts: DxtAccounts = dxTradeApiService.getDxtUser(request.args.get("user"))
                phase: Phases = phasesRepository.getPhasebyId(loginInfo.Phase_Id)

                # account_size = loginInfo.Account_size
                account_size = 5000
                statistic = DxtStatistics(accountCode, "", deals_result)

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
                dates.append(datetime.datetime.now().strftime("%Y-%m-%d"))

                minCloseDate = loginInfo.Initial_date
                maxCloseDate = max(dates)

                balanceEquity = BalanceEquity()
                balanceEquity.balance = balance
                balanceEquity.min_equity = min_equity
                balanceEquity.max_equity = max_equity
                balanceEquity.minCloseDate = minCloseDate
                balanceEquity.maxCloseDate = maxCloseDate

                dashboard = DxtAccountStatistics()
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
                mtAccounts: DxtAccounts = dxtAccountRepository.getMtAccountsbyUsername(
                    int(request.args.get("login")), request.args.get("username")
                )
                phase: Phases = phasesRepository.getPhasebyId(loginInfo.Phase_Id)

                dashboard = DxtAccountStatistics()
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

        return
    
    def post(self):

        login = request.args.get("login")
        user = request.args.get("user")
        account = request.args.get("account")

        # dxtRepository = DxtAccountRepository()
        # data = request.get_json()
        # dxtModel = DxtAccounts(**data)

        # dxtModel.createdAt = func.now()
        # dxtModel.updatedAt = func.now()
        # dxtModel.isActive = True

        # dxtRepository.createDxtAccount()

        if login is not None:
            dxTradeApiService = DxTradeApiService()
            result = dxTradeApiService.getDxtSessionToken()
            return jsonify({"token" : result})
        
        if user is not None and account is None:
            dxTradeApiService = DxTradeApiService()
            result = dxTradeApiService.registerDxtUser()
            jsonString = json.loads(result)
            return jsonify(jsonString)
        
        if account is not None and user is not None:
            dxTradeApiService = DxTradeApiService()
            result = dxTradeApiService.registerDxtAccount(user, account)
            jsonString = json.loads(result)
            return jsonify(jsonString)
    
        return

    def put(self):
        
        accountCode = request.args.get("accountCode")

        if accountCode is not None:
            dxTradeApiService = DxTradeApiService()
            data = request.get_json()

            status = data.get("status")
            expirationDate = data.get("expirationDate")
            credit = data.get("credit")
            metadata = data.get("metadata")

            result = dxTradeApiService.updateDxtAccount(accountCode, status, expirationDate, credit, metadata)
            return jsonify(result)

        return
    
    def delete(self):
        return
