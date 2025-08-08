from datetime import date, datetime
from model.Users.users import Users
from model.Orders.orders import Orders
from model.Withdrawal.refund import Refund
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from repositories.Orders.IOrdersRepository import IOrdersRepository
from repositories.Withdrawals.IRefundsRepository import IRefundsRepository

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
        "refundstatus": obj.refundstatus,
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
        "refundstatus": obj.refundstatus,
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


class RefundsRepository(IRefundsRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createRefunds(self, refunds: Refund):
        session = self.cn.getSession()
        try:
            max_sequence = (
                session.query(func.max(Refund.sequence))
                .filter_by(userId=refunds.userId)
                .scalar()
            )
            if max_sequence is None:
                max_sequence=0
                
            refunds.sequence = max_sequence + 1
            session.add(refunds)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating refund: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateRefunds(self, refunds: Refund):
        session = self.cn.getSession()
        try:
            old_refunds = (
                session.query(Refund).filter_by(id=refunds.id).first()
            )

            old_refunds.isRejected = refunds.isRejected
            old_refunds.isAproved = refunds.isAproved
            old_refunds.razon = refunds.razon
            old_refunds.requestedAt = refunds.requestedAt
            old_refunds.paymentMethod = refunds.paymentMethod
            old_refunds.refundstatus = refunds.refundstatus
            old_refunds.updatedAt = refunds.updatedAt
            old_refunds.updatedBy = refunds.updatedBy

            session.commit()
            return old_refunds
        finally:
            self.cn.closeSession(session)

    def deleteRefunds(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Refund).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting refund: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getRefundsById(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Refund).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getRefundsNameById(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Refund).filter_by(id=id).first()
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

    def getRefunds(self):
        session = self.cn.getSession()
        try:
            list = session.query(Refund).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getRefundsName(self):
        session = self.cn.getSession()
        try:
            list = session.query(Refund).all()
            refundList = []
            for withdraw in list:
                currentUser = session.query(Users).filter_by(id=withdraw.userId).first()
                refundList.append(
                    to_list_withname(
                        withdraw, currentUser.given_name + " " + currentUser.family_name
                    )
                )
            json_array_string = json.dumps(refundList)
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getRefundsNameUser(self, username: str):
        session = self.cn.getSession()
        try:
            currentUser = session.query(Users).filter_by(username=username).first()
            list = session.query(Refund).filter_by(userId=currentUser.id).all()
            refundList = []
            for withdraw in list:
                refundList.append(
                    to_list_withname(
                        withdraw, currentUser.given_name + " " + currentUser.family_name
                    )
                )
            json_array_string = json.dumps(refundList)
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getRefundsStats(self):
        session = self.cn.getSession()
        try:
            requested = (
                session.query(func.count(Refund.id).label("quantity"))
                .filter(Refund.refundstatus == 0)
                .first()
                .quantity
            )
            rejected = (
                session.query(func.count(Refund.id).label("quantity"))
                .filter(Refund.refundstatus == 1)
                .first()
                .quantity
            )
            approved = (
                session.query(func.count(Refund.id).label("quantity"))
                .filter(Refund.refundstatus == 2)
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

    def getRefundsStatsUser(self, username: str):
        session = self.cn.getSession()
        try:
            currentUser = session.query(Users).filter_by(username=username).first()
            requested = (
                session.query(func.count(Refund.id).label("quantity"))
                .filter(Refund.refundstatus == 0)
                .filter(Refund.userId == currentUser.id)
                .first()
                .quantity
            )
            rejected = (
                session.query(func.count(Refund.id).label("quantity"))
                .filter(Refund.refundstatus == 1)
                .filter(Refund.userId == currentUser.id)
                .first()
                .quantity
            )
            approved = (
                session.query(func.count(Refund.id).label("quantity"))
                .filter(Refund.refundstatus == 2)
                .filter(Refund.userId == currentUser.id)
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

    def getWithdrawalUserStat(self, username: str):
        session = self.cn.getSession()
        try:
            users = session.query(Users).filter_by(username=username).first()
            current_month = datetime.now().month

            query = session.query(Refund)
            query = query.filter(Refund.userId == users.id)
            query = query.filter(func.month(Refund.updatedAt) == current_month)

            # Obtener la suma de la columna "total"
            month_withdrawal = query.with_entities(func.sum(Refund.total)).scalar()

            query = session.query(Refund)
            query = query.filter(Refund.userId == users.id)
            query = query.filter(Refund.refundstatus == 0)
            query = query.filter(Refund.isAproved == None)
            pending_withdrawal = query.with_entities(func.sum(Refund.total)).scalar()

            query = session.query(Refund)
            query = query.filter(Refund.userId == users.id)
            query = query.filter(Refund.refundstatus == 2)
            query = query.filter(Refund.isAproved == True)
            total_withdrawal = query.with_entities(func.sum(Refund.total)).scalar()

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
