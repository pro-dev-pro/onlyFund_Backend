from datetime import date, datetime
from helpers.connectionDB import ConnectionDB
from model.Affiliates.UserMultiLevel import UserMultiLevel
from model.Affiliates.UserTier import UserTier
from model.Affiliates.UserUniLevel import UserUniLevel
from model.Orders.orders import Orders
from model.Memberships.memberships import Memberships
from model.Orders.ordersUser import OrdersUser
from model.Withdrawal.withdrawals import Withdrawals
from model.Users.users import Users
from model.Affiliates.affiliates import Affiliates
import json
from dotenv import load_dotenv
from sqlalchemy import func
import os
import sys
import decimal

from repositories.Affiliates.IAffiliatesRepository import IAffiliateRepository
from repositories.Affiliates.MultiLevelRepository import MultiLevelRepository
from repositories.Affiliates.TierGroupRepository import TierGroupRepository
from repositories.Affiliates.TierRepository import TierRepository
from repositories.Users.UsersRepository import UsersRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35
# engine.pool_preheat = True
# engine.pool_timeout = 300


def to_list_json(obj):
    return {
        "id": obj.id,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "userId": obj.userId,
        "userReferedId": obj.userReferedId,
        "affiliatePercentageId": obj.affiliatePercentageId,
        "isActive": obj.isActive,
    }


class AffiliateRepository(IAffiliateRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createAffiliate(self, affiliate: Affiliates):
        session = self.cn.getSession()
        try:
            session.add(affiliate)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating affiliate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateAffiliate(self, affiliate: Affiliates):
        session = self.cn.getSession()
        try:
            old_affiliate = session.query(Affiliates).filter_by(id=affiliate.id).first()
            old_affiliate.userId = affiliate.userId
            old_affiliate.userReferedId = affiliate.userReferedId
            old_affiliate.updatedBy = affiliate.updatedBy
            old_affiliate.updatedAt = func.now()
            old_affiliate.isActive = affiliate.isActive
            session.commit()
            return old_affiliate
        except Exception as e:
            session.rollback()
            print(f"Error updating affiliate: {e}")
            return None
        finally:
            self.cn.closeSession(session)

    def disableAffiliate(self, id: str):
        session = self.cn.getSession()
        try:
            affiliate = session.query(Affiliates).filter_by(id=id).first()
            affiliate.isActive = False
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error disabling affiliate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteAffiliates(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Affiliates).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error la delete: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getAffiliatebyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Affiliates).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getAffiliatebyUsername(self, username: str):
        session = self.cn.getSession()
        try:
            result = (
                session.query(Users).filter_by(nickname_referral_link=username).count()
            )
            count: bool = False
            if result > 0:
                count = True
            else:
                count = False
            return count
        except Exception as e:
            session.rollback()
            print(f"Error la delete: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getAffiliates(self):
        session = self.cn.getSession()
        try:
            list = session.query(Affiliates).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error la delete: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMyAffiliates(self, username: str):
        session = self.cn.getSession()
        multiLevelRepository = MultiLevelRepository()
        tierGroupRepository = TierGroupRepository()
        try:
            users = session.query(Users).filter_by(username=username).first()
            multiConfig = multiLevelRepository.getUserMultiConfig(users.id)
            my_percentage = 0
            if multiConfig == False:
                return []
            else:
                for per in multiConfig["levels"]:
                    if int(per["level"]) == 1:
                        my_percentage = int(per["percentage"]) / 100
                        break
            comUserList = []
            list = (
                session.query(Users)
                .filter(Users.username_referral_link == users.id)
                .all()
            )

            for u in list:

                orderuser = session.query(OrdersUser).filter_by(userId=u.id).first()
                if orderuser is None:
                    continue
                order = (
                    session.query(Orders)
                    .filter_by(id=orderuser.orderId, affiliateCode=users.username)
                    .first()
                )

                mem = (
                    session.query(Memberships).filter_by(id=order.membershipsId).first()
                )

                comUserList.append(
                    {
                        "user": u.given_name + " " + u.family_name,
                        "mail": u.mail,
                        "item": mem.name,
                        "total": str(order.total),
                        "date": order.createdAt.strftime("%Y-%m-%d"),
                        "commission": str(my_percentage * order.total),
                    }
                )

            session.close()
            return comUserList
        except Exception as e:
            session.rollback()
            print(f"Error la delete: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMyAffiliatesFiltered(
        self, username: str, fromdate: datetime, todate: datetime
    ):
        session = self.cn.getSession()
        try:
            users = session.query(Users).filter_by(username=username).first()
            comUserList = []
            list = (
                session.query(Affiliates)
                .filter_by(userReferedId=users.id)
                .filter(Affiliates.updatedAt.between(fromdate, todate))
                .all()
            )
            for affiliate in list:
                user = session.query(Users).filter_by(id=affiliate.userId).first()
                percentage = (affiliate.earnedComission / affiliate.totalCost) * 100
                orderuser = session.query(OrdersUser).filter_by(userId=user.id).first()
                order = session.query(Orders).filter_by(id=orderuser.orderId).first()
                mem = (
                    session.query(Memberships)
                    .filter_by(id=orderuser.membershipsId)
                    .first()
                )

                comUserList.append(
                    {
                        "user": user.given_name + " " + user.family_name,
                        "mail": user.mail,
                        "total": affiliate.totalCost,
                        "comission": affiliate.earnedComission,
                        "percentage": percentage,
                        "challenge": mem.name,
                        "paymentStatus": order.paymentStatus,
                    }
                )

            session.close()
            return comUserList
        except Exception as e:
            session.rollback()
            print(f"Error la delete: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getMyAffiliateStat(self, username: str):
        session = self.cn.getSession()
        try:
            users = session.query(Users).filter_by(username=username).first()

            totalPaidCommissions = (
                session.query(func.sum(Withdrawals.total).label("total"))
                .filter(
                    Withdrawals.userId == users.id,
                    Withdrawals.isAproved == True,
                    Withdrawals.withdrawalStatus == 2,
                )
                .first()
                .total
            )

            if totalPaidCommissions is None:
                totalPaidCommissions = 0

            usersRepository = UsersRepository()
            result = usersRepository.getValidateComission(users.id)

            commissionLabel = ""
            unRealizedPnL = 0
            paymentWallet = 0

            today = datetime.now().day

            if result["uni_result"] != 0:
                commissionLabel = "Uni-Level"

            if result["multi_result"] != 0:
                commissionLabel = "Multi-Level"

            if result["tier_result"] != 0:
                commissionLabel = "Tiers"
                tierRepository = TierRepository()
                usertier = tierRepository.getTierbyUsername(users.username)

                if today == usertier.withdrawalDay:
                    paymentWallet = usertier.percentage * users.monthlyAmount
                else:
                    unRealizedPnL = usertier.percentage * users.monthlyAmount
            return {
                "totalSales": str(users.totalAmount),
                "totalOrders": str(users.totalOrders),
                "totalPaidCommission": str(totalPaidCommissions),
                "monthlySales": str(users.monthlyAmount),
                "monthlyOrders": str(users.monthlyOrders),
                "unRealizedPnL": str(unRealizedPnL),
                "affiliatePaymentWallet": str(paymentWallet),
                "commissionType": commissionLabel,
                "paidLastMonth": str(users.paidLastMonth),
            }
        except Exception as e:
            session.rollback()
            print(f"Error la delete: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getAffiliatesStat(self):
        session = self.cn.getSession()
        try:
            usersRepository = UsersRepository()
            affiliates = (
                session.query(Affiliates).filter(Affiliates.isActive == True).all()
            )
            requestFlag: bool = False
            commission_mgm = []

            for affiliate in affiliates:
                com_pending = (
                    session.query(func.sum(Withdrawals.total).label("total"))
                    .filter(
                        Withdrawals.userId == affiliate.userReferedId,
                        Withdrawals.isAproved == False,
                        Withdrawals.withdrawalStatus == 0,
                    )
                    .first()
                    .total
                )
                com_paid = (
                    session.query(func.sum(Withdrawals.total).label("total"))
                    .filter(
                        Withdrawals.userId == affiliate.userReferedId,
                        Withdrawals.isAproved == True,
                        Withdrawals.withdrawalStatus == 2,
                    )
                    .first()
                    .total
                )
                if com_pending == None:
                    com_pending = 0
                if com_paid == None:
                    com_paid = 0
                if com_pending != None:
                    requestFlag: bool = True
                else:
                    requestFlag: bool = False

                user = session.query(Users).filter_by(id=affiliate.userId).first()
                com = usersRepository.getValidateComission(user.id)
                sponsor = (
                    session.query(Users).filter_by(id=affiliate.userReferedId).first()
                )
                tier_rank = "N/A"
                com_type = ""
                rank = ""
                if com["uni_result"] != 0:
                    tier_rank = "UniLevel"
                    com_type = "0"
                    rank = (
                        session.query(UserUniLevel)
                        .filter(UserUniLevel.userId == user.id)
                        .first()
                        .unilevelId
                    )
                if com["multi_result"] != 0:
                    tier_rank = "MultiLevel"
                    com_type = "1"
                    rank = (
                        session.query(UserMultiLevel)
                        .filter(UserMultiLevel.userId == user.id)
                        .first()
                        .multiLevelId
                    )
                if com["tier_result"] != 0:
                    tier_rank = "Tier"
                    com_type = "2"
                    rank = (
                        session.query(UserTier)
                        .filter(UserTier.userId == user.id)
                        .first()
                        .tierId
                    )

                commission_mgm.append(
                    {
                        "id": affiliate.id,
                        "user": user.username,
                        "userId": user.id,
                        "sponsor": sponsor.username,
                        "pending": com_pending,
                        "paid": com_paid,
                        "type": com_type,
                        "tier": tier_rank,
                        "requestFlag": requestFlag,
                        "selComType": com_type,
                        "selRank": rank,
                    }
                )
            session.close()
            return commission_mgm
        except Exception as e:
            session.rollback()
            print(f"Error la delete: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getUserAffiliateStat(self, username: str):
        session = self.cn.getSession()
        try:
            users = session.query(Users).filter_by(username=username).first()

            today = datetime.now()
            month = datetime.now().month

            query = session.query(Affiliates)
            query = query.filter(Affiliates.userReferedId == users.id)
            query = query.filter(Affiliates.createdAt == month)

            affiliate_month = query.with_entities(
                func.sum(Affiliates.totalCost)
            ).scalar()

            registered = (
                session.query(Affiliates).filter_by(userReferedId=users.id).count()
            )

            query = session.query(Affiliates)
            query = query.filter(Affiliates.userReferedId == users.id)
            query = query.filter(Affiliates.createdAt == today)

            affiliate_today = query.with_entities(
                func.sum(Affiliates.totalCost)
            ).scalar()

            query = session.query(Affiliates)
            query = query.filter(Affiliates.userReferedId == users.id)

            affiliate_total = query.with_entities(
                func.sum(Affiliates.totalCost)
            ).scalar()

            if affiliate_month == None:
                affiliate_month = 0
            if registered == None:
                registered = 0
            if affiliate_today == None:
                affiliate_today = 0
            if affiliate_total == None:
                affiliate_total = 0

            return {
                "affiliateMonth": affiliate_month,
                "registered": registered,
                "affiliateToday": affiliate_today,
                "affiliateTotal": affiliate_total,
            }
        except Exception as e:
            session.rollback()
            print(f"Error getting user affiliate stats: {e}")
        finally:
            self.cn.closeSession(session)
