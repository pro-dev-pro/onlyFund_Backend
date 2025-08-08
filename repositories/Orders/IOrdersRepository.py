from abc import ABC, abstractmethod

from sqlalchemy import DateTime
from model.Orders.ordersUser import OrdersUser
from model.Orders.orders import Orders


class IOrdersRepository(ABC):

    @abstractmethod
    def createOrder(self, order: Orders):
        pass

    @abstractmethod
    def updateOrder(self, order: Orders):
        pass

    @abstractmethod
    def deleteOrders(self, id: str):
        pass

    @abstractmethod
    def getOrderById(self, id: str):
        pass

    @abstractmethod
    def getOrderBytrasactionId(self, orderId: str):
        pass

    @abstractmethod
    def getOrders(self):
        pass

    @abstractmethod
    def getAdminStat(self):
        pass

    @abstractmethod
    def getLastOpenOrders(self):
        pass

    @abstractmethod
    def getLastOrderId(self):
        pass

    @abstractmethod
    def getTopRatedProduct(self):
        pass

    @abstractmethod
    def createUserOrder(self, ordersUser: OrdersUser):
        pass

    @abstractmethod
    def completedOrder(self, id: str):
        pass

    @abstractmethod
    def canceledOrder(self, id: str):
        pass

    @abstractmethod
    def getOrderUserStat(self, id: str):
        pass

    @abstractmethod
    def getOrdersByUserName(self, username: str):
        pass

    @abstractmethod
    def getFilteredOrders(fromDate: DateTime, to: DateTime):
        pass

    @abstractmethod
    def getOrderPaymentId(self, id: str):
        pass

    @abstractmethod
    def getAffiliateOrders(self):
        pass
