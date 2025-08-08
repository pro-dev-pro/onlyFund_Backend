from datetime import datetime
from typing import Optional, List

class CashTransaction:

    def __init__(self,
                account: str = None,
                transactionCode: str = None,
                orderCode: str = None,
                tradeCode: str = None,
                version: int = None,
                clientOrderId: int = None,
                type: str = None,
                value: float = None,
                currency: str = None,
                transactionTime: datetime = None):

        account: str = account
        transactionCode: str = transactionCode 
        orderCode: str = orderCode 
        tradeCode: str = tradeCode
        version: int = version
        clientOrderId: int = clientOrderId
        type: str = type
        value: float = value
        currency: str = currency
        transactionTime: datetime = transactionTime

    def __json__(self):
        return {
            "account": self.account,
            "transactionCode": self.transactionCode, 
            "orderCode": self.orderCode, 
            "tradeCode": self.tradeCode,
            "version": str(self.version),
            "clientOrderId": str(self.clientOrderId),
            "type": self.type,
            "value": str(self.value),
            "currency": str(self.currency),
            "transactionTime": str(self.transactionTime)
        }

class Execution:

    def __init__(self,
                account: str = None,
                executionCode: str = None,
                orderCode: str = None,
                updateOrderId: int = None,
                version: int = None,
                clientOrderId: int = None,
                actionCode: str = None,
                status: str = None,
                finalStatus: bool = None,
                filledQuantity: float = None,
                lastQuantity: float = None,
                filledQuantityNotional: float = None,
                lastQuantityNotional: float = None,
                transactionTime: datetime = None,
                rejectReason: Optional[str] = None,
                instrument: Optional[str] = None,
                remainingQuantity: Optional[int] = None,
                lastPrice: Optional[float] = None,
                averagePrice: Optional[float] = None):

        account: str = account
        executionCode: str = executionCode
        orderCode: str = orderCode
        updateOrderId: int = updateOrderId
        version: int = version
        clientOrderId: int = clientOrderId
        actionCode: str = actionCode
        status: str = status
        finalStatus: bool = finalStatus
        filledQuantity: float = filledQuantity
        lastQuantity: float = lastQuantity
        filledQuantityNotional: float = filledQuantityNotional
        lastQuantityNotional: float = lastQuantityNotional
        transactionTime: datetime = transactionTime
        rejectReason: Optional[str] = rejectReason
        instrument: Optional[str] = instrument
        remainingQuantity: Optional[int] = remainingQuantity
        lastPrice: Optional[float] = lastPrice
        averagePrice: Optional[float] = averagePrice

    def __json__(self):
        return {
            "account": self.account,
            "executionCode": self.executionCode,
            "orderCode": self.orderCode,
            "updateOrderId": str(self.updateOrderId),
            "version": str(self.version),
            "clientOrderId": str(self.clientOrderId),
            "actionCode": self.actionCode,
            "status": self.status,
            "finalStatus": self.finalStatus,
            "filledQuantity": str(self.filledQuantity),
            "lastQuantity": str(self.lastQuantity),
            "filledQuantityNotional": str(self.filledQuantityNotional),
            "lastQuantityNotional": str(self.lastQuantityNotional),
            "transactionTime": str(self.transactionTime),
            "rejectReason": self.rejectReason,
            "instrument": self.instrument,
            "remainingQuantity": str(self.remainingQuantity),
            "lastPrice": str(self.lastPrice),
            "averagePrice": str(self.averagePrice)
        }

class Leg:

    def __init__(
            self,
            instrument: str = None,
            positionEffect: str = None,
            positionCode: int = None,
            legRatio: int = None,
            quantity: float = None,
            filledQuantity: float = None,
            remainingQuantity: int = None,
            averagePrice: float = None):
 
        instrument: str = instrument
        positionEffect: str = positionEffect
        positionCode: int = positionCode
        legRatio: int = legRatio
        quantity: float = quantity
        filledQuantity: float = filledQuantity
        remainingQuantity: int = remainingQuantity
        averagePrice: float = averagePrice

    def __json__(self):
        return {
            "instrument": self.instrument,
            "positionEffect": self.positionEffect,
            "positionCode": str(self.positionCode),
            "legRatio": str(self.legRatio),
            "quantity": str(self.quantity),
            "filledQuantity": str(self.filledQuantity),
            "remainingQuantity": str(self.remainingQuantity),
            "averagePrice": str(self.averagePrice)
        }

class Order:

    def __init__(
            self,    
            account: str = None,
            version: int = None,
            orderId: int = None,
            orderCode: str = None,
            clientOrderId: int = None,
            actionCode: str = None,
            legCount: int = None,
            type: str = None,
            instrument: str = None,
            status: str = None,
            finalStatus: bool = None,
            legs: List[Leg] = None,
            side: str = None,
            tif: str = None,
            issueTime: datetime = None,
            transactionTime: datetime = None,
            executions: List[Execution] = None,
            cashTransactions: List[CashTransaction] = None):

        account: str = account
        version: int = version
        orderId: int = orderId
        orderCode: str = orderCode
        clientOrderId: int = clientOrderId
        actionCode: str = actionCode
        legCount: int = legCount
        type: str = type
        instrument: str = instrument
        status: str = status
        finalStatus: bool = finalStatus
        legs: List[Leg] = legs
        side: str = side
        tif: str = tif
        issueTime: datetime = issueTime
        transactionTime: datetime = transactionTime
        executions: List[Execution] = executions
        cashTransactions: List[CashTransaction] = cashTransactions  
    
    def __json__(self):
        return {
            "account": self.account,
            "version": str(self.version),
            "orderId": str(self.orderId),
            "orderCode": self.orderCode,
            "clientOrderId": str(self.clientOrderId),
            "actionCode": self.actionCode,
            "legCount": str(self.legCount),
            "type": self.type,
            "instrument": self.instrument,
            "status": self.status,
            "finalStatus": self.finalStatus,
            "legs": self.legs,
            "side": self.side,
            "tif": self.tif,
            "issueTime": str(self.issueTime),
            "transactionTime": str(self.transactionTime),
            "executions": self.executions,
            "cashTransactions": self.cashTransactions  
        }
        

class OrdersDxt:

    def __init__(self,
                orders: List[Order] = None):
        
        orders: List[Order] = orders
