from abc import ABC, abstractmethod

from model.Transactions.transactions import Transactions


class ITransactionsRepository(ABC):

    @abstractmethod
    def createTransaction(self, transaction: Transactions):
        pass

    @abstractmethod
    def updateTransaction(self, transaction: Transactions):
        pass

    @abstractmethod
    def deleteTransactions(self, id: str):
        pass

    @abstractmethod
    def getTransactionbyId(self, id: str):
        pass

    @abstractmethod
    def getTransactions(self):
        pass