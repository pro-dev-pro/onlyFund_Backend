from abc import ABC, abstractmethod
from model.Withdrawal.refund import Refund



class IRefundsRepository(ABC):

    @abstractmethod
    def createRefunds(self, Refunds: Refund):
        pass

    @abstractmethod
    def updateRefunds(self, Refunds: Refund):
        pass

    @abstractmethod
    def deleteRefunds(self, id: str):
        pass
    


    @abstractmethod
    def getRefundsById(self, id: str):
        pass

    @abstractmethod
    def getRefunds(self):
        pass

    @abstractmethod
    def getRefundsName(self):
        pass
    @abstractmethod
    def getRefundsNameUser(self, username: str):
        pass

    @abstractmethod
    def getRefundsNameById(self,id: str):
        pass

