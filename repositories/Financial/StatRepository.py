from datetime import date, timedelta
from datetime import datetime
from decimal import Decimal
from model.MtAccounts.mtAccounts import MtAccounts
from model.Orders.orders import Orders
from model.Orders.ordersUser import OrdersUser
from model.Setting.setting import Settings
from model.Withdrawal.payouts import Payout
from model.Withdrawal.refund import Refund
from model.Withdrawal.withdrawals import Withdrawals
from entities.Financial.FinancialStats import FinancialStat
from repositories.Financial.IStatRepository import IStatRepository
from dotenv import load_dotenv
from sqlalchemy import Date, func
from helpers.connectionDB import ConnectionDB
import os
import sys
from repositories.Kyc.IKycRepository import IKycRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35  
# engine.pool_preheat = True
# engine.pool_timeout = 300 

# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session(expire_on_commit=False)

class StatRepository(IStatRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def getFinancialStats(self, startDate: Date, endDate: Date):
        session = self.cn.getSession()
        try:

            financialStat = FinancialStat()
            date_format = "%Y-%m-%d"

            first_date = session.query(Settings).filter_by(module="financial").first()
            if startDate == None:
                startDate = datetime.strptime(first_date.value, date_format)
            if endDate == None:
                endDate = date.today()

            whole_sum = (
                session.query(func.sum(Orders.total - Orders.tax))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    Orders.updatedAt.between(startDate, endDate),
                )
                .one()
            )
            total_withdrawal = (
                session.query(func.sum(Withdrawals.total))
                .filter(
                    Withdrawals.withdrawalStatus == 2,
                    Withdrawals.updatedAt.between(startDate, endDate),
                )
                .one()
            )
            total_refund = (
                session.query(func.sum(Refund.total))
                .filter(
                    Refund.refundstatus == 2,
                    Refund.updatedAt.between(startDate, endDate),
                )
                .one()
            )
            total_payouts = (
                session.query(func.sum(Payout.total))
                .filter(
                    Payout.payoutstatus == 2,
                    Payout.updatedAt.between(startDate, endDate),
                )
                .one()
            )

            if total_withdrawal._data[0] == None:
                total_withdrawal = 0
            else:
                total_withdrawal = total_withdrawal._data[0]
            if total_refund._data[0] == None:
                total_refund = 0
            else:
                total_refund = total_refund._data[0]
            if total_payouts._data[0] == None:
                total_payouts = 0
            else:
                total_payouts = total_payouts._data[0]
            if whole_sum._data[0] == None:
                whole_sum = 0
            else:
                whole_sum = whole_sum._data[0]

            financialStat.primaryIncome = float(whole_sum) - (
                float(total_withdrawal) + float(total_refund) + float(total_payouts)
            )

            today = date.today()
            month = today.month
            year = today.year

            today_sum = (
                session.query(func.sum(Orders.total))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    func.cast(Orders.updatedAt, Date) == today,
                )
                .one()
            )
            month_sum = (
                session.query(func.sum(Orders.total))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    func.extract("month", Orders.updatedAt) == month,
                )
                .one()
            )

            week_sum = (
                session.query(func.sum(Orders.total - Orders.tax))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    Orders.updatedAt.between(today - timedelta(days=7), today),
                )
                .one()
            )
            year_sum = (
                session.query(func.sum(Orders.total))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    func.extract("year", Orders.updatedAt) == year,
                )
                .one()
            )

            lifetime_sum = (
                session.query(func.sum(Orders.total - Orders.tax))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    Orders.updatedAt.between(startDate, today),
                )
                .one()
            )

            if today_sum._data[0] == None:
                today_sum = 0
            else:
                today_sum = today_sum._data[0]
            if week_sum._data[0] == None:
                week_sum = 0
            else:
                week_sum = week_sum._data[0]
            if month_sum._data[0] == None:
                month_sum = 0
            else:
                month_sum = month_sum._data[0]
            if year_sum._data[0] == None:
                year_sum = 0
            else:
                year_sum = year_sum._data[0]
            if lifetime_sum._data[0] == None:
                lifetime_sum = 0
            else:
                lifetime_sum = lifetime_sum._data[0]

            financialStat.totalSalesToday = float(today_sum)
            financialStat.totalSalesWeek = float(week_sum)
            financialStat.totalSalesMonth = float(month_sum)
            financialStat.totasSalesYear = float(year_sum)
            financialStat.totalSales = float(lifetime_sum)

            fees_sum = (
                session.query(func.sum(Orders.tax))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    Orders.updatedAt.between(startDate, endDate),
                )
                .one()
            )

            if fees_sum._data[0] == None:
                fees_sum = 0
            else:
                fees_sum = fees_sum._data[0]

            financialStat.totalPaymentsFees = float(fees_sum)

            crypto_sum = (
                session.query(func.sum(Orders.tax))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    Orders.paymentMethod == "CRYPTO",
                    Orders.updatedAt.between(startDate, endDate),
                )
                .one()
            )

            fiat_sum = (
                session.query(func.sum(Orders.tax))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    Orders.paymentMethod == "CARD",
                    Orders.updatedAt.between(startDate, endDate),
                )
                .one()
            )

            if crypto_sum._data[0] == None:
                crypto_sum = 0
            else:
                crypto_sum = crypto_sum._data[0]

            if fiat_sum._data[0] == None:
                fiat_sum = 0
            else:
                fiat_sum = fiat_sum._data[0]

            financialStat.totalFeesPaidCryptoChill = crypto_sum
            financialStat.totalFeesPaidNFG = float(fiat_sum)

            directsales_sum = (
                session.query(func.sum(Orders.tax))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    Orders.affiliateCode == None,
                    Orders.updatedAt.between(startDate, endDate),
                )
                .one()
            )

            affiliates_sum = (
                session.query(func.sum(Orders.tax))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    Orders.affiliateCode != None,
                    Orders.updatedAt.between(startDate, endDate),
                )
                .one()
            )

            if directsales_sum._data[0] == None:
                directsales_sum = 0
            else:
                directsales_sum = directsales_sum._data[0]

            if affiliates_sum._data[0] == None:
                affiliates_sum = 0
            else:
                affiliates_sum = affiliates_sum._data[0]

            financialStat.totalDirectSalesCompany = float(directsales_sum)
            financialStat.totalSalesFromAffiliates = float(affiliates_sum)

            refund_qty = (
                session.query(func.count(Refund.id).label("quantity"))
                .filter(
                    Refund.refundstatus == 2,
                    Refund.updatedAt.between(startDate, endDate),
                )
                .first()
                .quantity
            )

            challenge_sold_qty = (
                session.query(func.count(Orders.id).label("quantity"))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    Orders.updatedAt.between(startDate, endDate),
                )
                .first()
                .quantity
            )

            challenge_lost_qty = (
                session.query(func.count(MtAccounts.id).label("quantity"))
                .filter(
                    MtAccounts.isLive == False,
                    MtAccounts.isActive == False,
                    MtAccounts.updatedAt.between(startDate, endDate),
                )
                .first()
                .quantity
            )

            challenge_ongoing_pty = (
                session.query(func.count(OrdersUser.id).label("quantity"))
                .filter(
                    OrdersUser.phaseStatus == 0,
                    OrdersUser.updatedAt.between(startDate, endDate),
                )
                .first()
                .quantity
            )
            

            funded_lost_qty = (
                session.query(func.count(MtAccounts.id).label("quantity"))
                .filter(
                    MtAccounts.isLive == True,
                    MtAccounts.isActive == False,
                    MtAccounts.updatedAt.between(startDate, endDate),
                )
                .first()
                .quantity
            )

            funded_active_qty = (
                session.query(func.count(MtAccounts.id).label("quantity"))
                .filter(
                    MtAccounts.isLive == True,
                    MtAccounts.isActive == True,
                    MtAccounts.updatedAt.between(startDate, endDate),
                )
                .first()
                .quantity
            )

            discount_sum = (
                session.query(func.sum(Orders.discount))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    Orders.updatedAt.between(startDate, endDate),
                )
                .first()
            )

            if discount_sum._data[0] == None:
                discount_sum = 0
            else:
                discount_sum = discount_sum._data[0]

            financialStat.refunds = refund_qty
            financialStat.challengesSold = challenge_sold_qty
            financialStat.challengeLosts = challenge_lost_qty
            financialStat.ongoingChallenges = challenge_ongoing_pty
            financialStat.fundedAccountsLost = funded_lost_qty
            financialStat.activeFundedAccounts = funded_active_qty
            financialStat.totalDiscountCoupons = discount_sum

            session.close()
            return financialStat.__json__()
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)