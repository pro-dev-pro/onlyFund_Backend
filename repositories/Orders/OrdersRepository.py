from datetime import date
from helpers.connectionDB import ConnectionDB
from model.Memberships.memberships import Memberships
from model.PaymentMethods.paymentMethod import PaymentMethod
from model.Users.users import Users
from model.Affiliates.affiliates import Affiliates
from model.Orders.ordersUser import OrdersUser
from model.Orders.orders import Orders
import json

from typing import List
from dotenv import load_dotenv
from sqlalchemy import Date, DateTime, cast, func, update
from datetime import date
import os
import sys

from repositories.Affiliates.MultiLevelRepository import MultiLevelRepository
from repositories.Affiliates.TierGroupRepository import TierGroupRepository
from repositories.Memberships.MembershipsRepository import MembershipsRepository
from repositories.Orders.IOrdersRepository import IOrdersRepository
from repositories.Users.UsersRepository import UsersRepository
from services.affiliatelogic.levels import Levels

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


def to_list_json(obj):
    return {
        "id": obj.id,
        "total": str(obj.total),
        "tax": str(obj.tax),
        "email": obj.email,
        "discount": str(obj.discount),
        "unitPrice": str(obj.unitPrice),
        "items": obj.items,
        "details": obj.details,
        "orderStatus": obj.orderStatus,
        "orderType": obj.orderType,
        "couponCode": obj.couponCode,
        "affiliateCode": obj.affiliateCode,
        "paymentId": obj.paymentId,
        "paymentMethod": obj.paymentMethod,
        "paymentStatus": obj.paymentStatus,
        "trasactionId": obj.trasactionId,
        "addons": obj.addons,
        "termsAccept": obj.termsAccept,
        "userId": obj.userId,
        "asInvoice": obj.asInvoice,
        "asCoupon": obj.asCoupon,
        "asAffiliate": obj.asAffiliate,
        "asAddons": obj.asAddons,
        "isActive": obj.isActive,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
    }


def to_list_json_womail(obj):
    return {
        "id": obj.id,
        "total": str(obj.total),
        "tax": str(obj.tax),
        "discount": str(obj.discount),
        "unitPrice": str(obj.unitPrice),
        "items": obj.items,
        "details": obj.details,
        "orderStatus": obj.orderStatus,
        "orderType": obj.orderType,
        "couponCode": obj.couponCode,
        "affiliateCode": obj.affiliateCode,
        "paymentId": obj.paymentId,
        "paymentMethod": obj.paymentMethod,
        "paymentStatus": obj.paymentStatus,
        "trasactionId": obj.trasactionId,
        "addons": obj.addons,
        "termsAccept": obj.termsAccept,
        "userId": obj.userId,
        "asInvoice": obj.asInvoice,
        "asCoupon": obj.asCoupon,
        "asAffiliate": obj.asAffiliate,
        "asAddons": obj.asAddons,
        "isActive": obj.isActive,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
    }


def rated_list_json(obj):
    return {"item": obj.item, "quantity": obj.quantity}


class OrdersRepository(IOrdersRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createOrder(self, order: Orders):
        session = self.cn.getSession()
        try:
            session.add(order)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating order: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateOrder(self, order: Orders):

        session = self.cn.getSession()
        try:
            session.query(Orders).filter_by(id=order.id).update(
                {
                    "details": order.details,
                    "total": order.total,
                    "invoiceFile": order.invoiceFile,
                    "asInvoice": order.asInvoice,
                    "discount": order.discount,
                    "userId": order.userId,
                    "orderStatus": order.orderStatus,
                    "paymentStatus": order.paymentStatus,
                    "updatedBy": order.updatedBy,
                    "updatedAt": order.updatedAt,
                }
            )
            session.commit()
            return order
        except Exception as e:
            session.rollback()
            print(f"Error updating order: {e}")
            return None
        finally:
            self.cn.closeSession(session)

    def deleteOrders(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Orders).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting order: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getOrderById(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Orders).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getOrderPaymentId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Orders).filter_by(paymentId=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getOrderBytrasactionId(self, trasactionId: str):
        session = self.cn.getSession()
        try:
            result = session.query(Orders).filter_by(trasactionId=trasactionId).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getOrders(self):
        session = self.cn.getSession()
        try:
            list = session.query(Orders).order_by(Orders.createdAt.desc()).all()
            fixList = []
            for o in list:
                u = session.query(Users).filter(Users.id == o.userId).first()
                if u is None:
                    continue
                o.email = u.mail
                fixList.append(o)

            json_array_string = json.dumps([to_list_json(obj) for obj in fixList])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error canceling order: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getAdminStat(self):
        session = self.cn.getSession()
        try:
            today = date.today()
            month = today.month

            today_sum_result = (
                session.query(func.sum(Orders.total))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    cast(Orders.updatedAt, Date) == today,
                )
                .one()
            )
            month_sum_result = (
                session.query(func.sum(Orders.total))
                .filter(
                    Orders.orderStatus == "completed",
                    Orders.paymentStatus == "paid",
                    func.extract("month", Orders.updatedAt) == month,
                )
                .one()
            )

            today_sum = today_sum_result[0] if today_sum_result[0] is not None else 0
            month_sum = month_sum_result[0] if month_sum_result[0] is not None else 0

            return {"today_sum": today_sum, "month_sum": month_sum}
        except Exception as e:
            session.rollback()
            print(f"Error canceling order: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getLastOpenOrders(self):
        session = self.cn.getSession()
        try:
            list = (
                session.query(Orders).order_by(Orders.createdAt.desc()).limit(5).all()
            )
            fixList = []
            for o in list:
                u = session.query(Users).filter(Users.id == o.userId).first()
                if o.paymentMethod == "card":
                    paymentMethod = (
                        session.query(PaymentMethod)
                        .filter(
                            PaymentMethod.type == "fiat",
                            PaymentMethod.isDefault == True,
                        )
                        .first()
                    )
                    o.paymentMethod = paymentMethod.paymentName
                else:
                    paymentMethod = (
                        session.query(PaymentMethod)
                        .filter(
                            PaymentMethod.type == "crypto",
                            PaymentMethod.isDefault == True,
                        )
                        .first()
                    )
                    o.paymentMethod = paymentMethod.paymentName
                if u is None:
                    continue

                o.email = u.mail
                fixList.append(o)

            json_array_string = json.dumps([to_list_json(obj) for obj in fixList])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error canceling order: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTopRatedProduct(self):
        session = self.cn.getSession()
        try:
            result = (
                session.query(
                    Orders.items.distinct().label("item"),
                    func.count(Orders.items).label("quantity"),
                )
                .group_by(Orders.items)
                .order_by(func.count(Orders.items).desc())
                .all()
            )
            json_array_string = json.dumps([rated_list_json(obj) for obj in result])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getLastOrderId(self):
        session = self.cn.getSession()
        try:
            result = session.query(Orders).count() + 1
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def createUserOrder(self, ordersUser: OrdersUser):
        session = self.cn.getSession()
        try:
            session.add(ordersUser)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating user order: {e}")
        finally:
            self.cn.closeSession(session)

    def completedOrder(self, id: str):
        session = self.cn.getSession()
        try:
            query = update(Orders).where(Orders.id == id)
            query = query.values(orderStatus="completed")
            session.execute(query)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error completing order: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def canceledOrder(self, id: str):
        session = self.cn.getSession()
        try:
            query = update(Orders).where(Orders.id == id)
            query = query.values(orderStatus="canceled")
            session.execute(query)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error canceling order: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getOrderUserStat(self, username: str):
        session = self.cn.getSession()
        try:
            users = session.query(Users).filter_by(username=username).first()
            
            userIdList = (
                session.query(Orders).filter_by(affiliateCode=users.username, orderStatus="completed").limit(10).all()
            )

            lastPurchase = []
            if userIdList == []:
                return []
            for userId in userIdList:
                
                users = session.query(Users).filter_by(id=userId.userId).first()

                if users.picture is None:
                    users.picture='/img/avatars/1.svg'
                lastPurchase.append(
                    {
                        "name": users.given_name + " " + users.family_name,
                        "avatar": users.picture,
                        "challenge": userId.details,
                        "cost": userId.total,
                    }
                )
            return lastPurchase
        except Exception as e:
            session.rollback()
            print(f"Error canceling order: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getOrdersByUserName(self, username: str):
        session = self.cn.getSession()
        try:
            users = session.query(Users).filter_by(username=username).first()
            list = (
                session.query(Orders)
                .filter_by(userId=users.id)
                .order_by(Orders.createdAt.desc())
                .all()
            )

            json_array_string = json.dumps([to_list_json_womail(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error canceling order: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getAffiliateOrders(self):
        levels = Levels()
        paidtoaffiliates = []
        session = self.cn.getSession()
        try:
            orders = (
                session.query(Orders)
                .filter(Orders.orderStatus == "completed", Orders.affiliateCode != None)
                .all()
            )
            for order in orders:

                paidtoList = levels.buildCommissionSystemView(
                    order.affiliateCode,
                    order.total,
                    order.userId,
                    order.items,
                    order.trasactionId,
                    order.updatedAt,
                )
                if len(paidtoList) == 0:
                    continue
                for paidto in paidtoList:
                    paidtoaffiliates.append(paidto)
            json_array_string = json.dumps(paidtoaffiliates)
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error canceling order: {e}")
            return json.loads('[]')
        finally:
            self.cn.closeSession(session)

    def getFilteredOrders(self, fromDate: DateTime, to: DateTime):
        session = self.cn.getSession()
        try:
            includeCols = [
                Orders.total,
                Orders.tax,
                Orders.unitPrice,
                Orders.discount,
                Orders.items,
                Orders.details,
                Orders.orderStatus,
                Orders.orderType,
                Orders.couponCode,
                Orders.affiliateCode,
                Orders.paymentId,
                Orders.paymentMethod,
                Orders.paymentStatus,
                Orders.trasactionId,
                Orders.termsAccept,
                Orders.updatedAt,
                Orders.createdAt,
                Orders.createdBy,
                Orders.updatedBy,
            ]
            list = (
                session.query(*includeCols)
                .filter(Orders.updatedAt.between(fromDate, to))
                .order_by(Orders.createdAt.desc())
                .all()
            )
            return list
        except Exception as e:
            session.rollback()
            print(f"Error canceling order: {e}")
            return False
        finally:
            self.cn.closeSession(session)
