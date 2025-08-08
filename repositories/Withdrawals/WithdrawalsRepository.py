from datetime import date, datetime
from model.Users.users import Users
from model.Orders.orders import Orders
from model.Withdrawal.withdrawals import Withdrawals
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from repositories.Orders.IOrdersRepository import IOrdersRepository
from repositories.Withdrawals.IWithdrawalsRepository import IWithdrawalsRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35  
# engine.pool_preheat = True
# engine.pool_timeout = 300 

# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session(expire_on_commit=False)

def to_list_json(obj):
    return {
        "id": str(obj.id),
        "total": str(obj.total),
        "paymentMethod": obj.paymentMethod,
        "requestedAt": obj.requestedAt.strftime("%Y-%m-%d"),
        "userId": obj.userId,
        "withdrawalStatus": obj.withdrawalStatus,
        "sequence": obj.sequence,
        "isAproved": obj.isAproved,
        "isRejected": obj.isRejected,
        "razon": obj.razon,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }

def to_list_withname(obj, name: str):
    return {
        "id": str(obj.id),
        "total": str(obj.total),
        "paymentMethod": obj.paymentMethod,
        "requestedAt": obj.requestedAt.strftime("%Y-%m-%d"),
        "username": name,
        "userId": obj.userId,
        "withdrawalStatus": obj.withdrawalStatus,
        "sequence": obj.sequence,
        "isAproved": obj.isAproved,
        "isRejected": obj.isRejected,
        "razon": obj.razon,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }

class WithdrawalsRepository(IWithdrawalsRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createWithdrawals(self, withdrawals: Withdrawals):
        session = self.cn.getSession()
        try:
            max_sequence = (
                session.query(func.max(Withdrawals.sequence))
                .filter_by(userId=withdrawals.userId)
                .scalar()
            )
            if max_sequence is None:
                max_sequence=0
                
            withdrawals.sequence = max_sequence + 1
            session.add(withdrawals)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating wiithdrawal: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateWithdrawals(self, withdrawals: Withdrawals):
        session = self.cn.getSession()
        try:
            old_withdrawals = (
                session.query(Withdrawals).filter_by(id=withdrawals.id).first()
            )

            old_withdrawals.isRejected = withdrawals.isRejected
            old_withdrawals.isAproved = withdrawals.isAproved
            old_withdrawals.razon = withdrawals.razon
            old_withdrawals.requestedAt = withdrawals.requestedAt
            old_withdrawals.paymentMethod = withdrawals.paymentMethod
            old_withdrawals.withdrawalStatus = withdrawals.withdrawalStatus
            old_withdrawals.updatedAt = withdrawals.updatedAt
            old_withdrawals.updatedBy = withdrawals.updatedBy

            session.commit()
            return old_withdrawals
        finally:
            self.cn.closeSession(session)

    def deleteWithdrawals(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Withdrawals).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting withdrawal: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getWithdrawalsById(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Withdrawals).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getWithdrawalsNameById(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Withdrawals).filter_by(id=id).first()
            currentUser = session.query(Users).filter_by(id=result.userId).first()
            return to_list_withname(
                result, currentUser.given_name + " " + currentUser.family_name
            )
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getWithdrawals(self):
        session = self.cn.getSession()
        try:
            list = session.query(Withdrawals).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getWithdrawalsName(self):
        session = self.cn.getSession()
        try:
            list = session.query(Withdrawals).all()
            withdrawList = []
            for withdraw in list:
                currentUser = session.query(Users).filter_by(id=withdraw.userId).first()
                withdrawList.append(
                    to_list_withname(
                        withdraw, currentUser.given_name + " " + currentUser.family_name
                    )
                )
            json_array_string = json.dumps(withdrawList)
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getWithdrawalsNameUser(self, username: str):
        session = self.cn.getSession()
        try:
            currentUser = session.query(Users).filter_by(username=username).first()
            list = session.query(Withdrawals).filter_by(userId=currentUser.id).all()
            withdrawList = []
            for withdraw in list:
                withdrawList.append(
                    to_list_withname(
                        withdraw, currentUser.given_name + " " + currentUser.family_name
                    )
                )
            json_array_string = json.dumps(withdrawList)
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getWithdrawalsStats(self):
        session = self.cn.getSession()
        try:
            requested = (
                session.query(func.count(Withdrawals.id).label("quantity"))
                .filter(Withdrawals.withdrawalStatus == 0)
                .first()
                .quantity
            )
            rejected = (
                session.query(func.count(Withdrawals.id).label("quantity"))
                .filter(Withdrawals.withdrawalStatus == 1)
                .first()
                .quantity
            )
            approved = (
                session.query(func.count(Withdrawals.id).label("quantity"))
                .filter(Withdrawals.withdrawalStatus == 2)
                .first()
                .quantity
            )
            return {
                "requested": requested,
                "rejected": rejected,
                "approved": approved,
            }
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getWithdrawalsStatsUser(self, username: str):
        session = self.cn.getSession()
        try:
            currentUser = session.query(Users).filter_by(username=username).first()
            requested = (
                session.query(func.count(Withdrawals.id).label("quantity"))
                .filter(Withdrawals.withdrawalStatus == 0)
                .filter(Withdrawals.userId == currentUser.id)
                .first()
                .quantity
            )
            rejected = (
                session.query(func.count(Withdrawals.id).label("quantity"))
                .filter(Withdrawals.withdrawalStatus == 1)
                .filter(Withdrawals.userId == currentUser.id)
                .first()
                .quantity
            )
            approved = (
                session.query(func.count(Withdrawals.id).label("quantity"))
                .filter(Withdrawals.withdrawalStatus == 2)
                .filter(Withdrawals.userId == currentUser.id)
                .first()
                .quantity
            )
            return {
                "requested": requested,
                "rejected": rejected,
                "approved": approved,
            }
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getWithdrawalsStat(self):
        session = self.cn.getSession()
        try:
            affiliate_income = (
                session.query(func.sum(Orders.total).label("total"))
                .filter(
                    Orders.asAffiliate == 1,
                    Orders.paymentStatus == "paid",
                    Orders.orderStatus == "completed",
                )
                .first()
                .total
            )
            affiliate_sales = (
                session.query(func.count(Orders.id).label("quantity"))
                .filter(
                    Orders.asAffiliate == 1,
                    Orders.paymentStatus == "paid",
                    Orders.orderStatus == "completed",
                )
                .first()
                .quantity
            )
            affiliate_abandoned = (
                session.query(func.count(Orders.id).label("quantity"))
                .filter(
                    Orders.asAffiliate == 1,
                    Orders.paymentStatus == "draft",
                    Orders.orderStatus == "pending",
                )
                .first()
                .quantity
            )
            direct_income = (
                session.query(func.sum(Orders.total).label("total"))
                .filter(
                    Orders.asAffiliate == 0,
                    Orders.paymentStatus == "paid",
                    Orders.orderStatus == "completed",
                )
                .first()
                .total
            )
            direct_sales = (
                session.query(func.count(Orders.id).label("quantity"))
                .filter(
                    Orders.asAffiliate == 0,
                    Orders.paymentStatus == "paid",
                    Orders.orderStatus == "completed",
                )
                .first()
                .quantity
            )
            direct_abandoned = (
                session.query(func.count(Orders.id).label("quantity"))
                .filter(
                    Orders.asAffiliate == 0,
                    Orders.paymentStatus == "draft",
                    Orders.orderStatus == "pending",
                )
                .first()
                .quantity
            )

            commission_paid = (
                session.query(func.sum(Withdrawals.total).label("total"))
                .filter(
                    Withdrawals.isAproved == True,
                    Withdrawals.withdrawalStatus == 2,
                )
                .first()
                .total
            )

            total_income = (
                session.query(func.sum(Orders.total).label("total"))
                .filter(
                    Orders.paymentStatus == "paid",
                    Orders.orderStatus == "completed",
                )
                .first()
                .total
            )

            topSellers = (
                session.query(
                    Orders.affiliateCode.label("user"),
                    func.count(Orders.id).label("quantity"),
                )
                .filter(
                    Orders.asAffiliate == 1,
                    Orders.paymentStatus == "paid",
                    Orders.orderStatus == "completed",
                )
                .group_by(Orders.affiliateCode)
                .order_by(func.count(Orders.id).desc())
                .limit(3)
            ).all()

            topSellerList = []
            for seller in topSellers:
                usr = session.query(Users).filter_by(username=seller[0]).first()
                if usr == None:
                    continue
                topSellerList.append(
                    {
                        "name": usr.given_name + " " + usr.family_name,
                        "profile": usr.picture,
                        "quantity": seller[1],
                    }
                )

            if affiliate_income == None:
                affiliate_income = 0
            if affiliate_sales == None:
                affiliate_sales = 0
            if affiliate_abandoned == None:
                affiliate_abandoned = 0
            if direct_income == None:
                direct_income = 0
            if direct_sales == None:
                direct_sales = 0
            if direct_abandoned == None:
                direct_abandoned = 0
            if commission_paid == None:
                commission_paid = 0
            if total_income == None:
                total_income = 0

            propfirm_income = total_income - commission_paid

            if propfirm_income == None:
                propfirm_income = 0

            return {
                "affiliateIncome": affiliate_income,
                "affiliateSales": affiliate_sales,
                "affiliateAbandoned": affiliate_abandoned,
                "directIncome": direct_income,
                "directSales": direct_sales,
                "directAbandoned": direct_abandoned,
                "commissionPaid": commission_paid,
                "propfirmIncome": propfirm_income,
                "topSeller": topSellerList,
            }
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getWithdrawalUserStat(self, username: str):
        session = self.cn.getSession()
        try:
            users = session.query(Users).filter_by(username=username).first()
            current_month = datetime.now().month

            query = session.query(Withdrawals)
            query = query.filter(Withdrawals.userId == users.id)
            query = query.filter(func.month(Withdrawals.updatedAt) == current_month)

            # Obtener la suma de la columna "total"
            month_withdrawal = query.with_entities(func.sum(Withdrawals.total)).scalar()

            query = session.query(Withdrawals)
            query = query.filter(Withdrawals.userId == users.id)
            query = query.filter(Withdrawals.withdrawalStatus == 0)
            query = query.filter(Withdrawals.isAproved == None)
            pending_withdrawal = query.with_entities(func.sum(Withdrawals.total)).scalar()

            query = session.query(Withdrawals)
            query = query.filter(Withdrawals.userId == users.id)
            query = query.filter(Withdrawals.withdrawalStatus == 2)
            query = query.filter(Withdrawals.isAproved == True)
            total_withdrawal = query.with_entities(func.sum(Withdrawals.total)).scalar()

            if month_withdrawal == None:
                month_withdrawal = 0
            if pending_withdrawal == None:
                pending_withdrawal = 0
            if total_withdrawal == None:
                total_withdrawal = 0

            return {
                "monthWithdrawal": month_withdrawal,
                "pendingWithdrawal": pending_withdrawal,
                "totalWithdrawal": total_withdrawal,
            }
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
