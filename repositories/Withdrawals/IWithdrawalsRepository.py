from abc import ABC, abstractmethod
from model.Withdrawal.withdrawals import Withdrawals



class IWithdrawalsRepository(ABC):

    @abstractmethod
    def createWithdrawals(self, withdrawals: Withdrawals):
        pass

    @abstractmethod
    def updateWithdrawals(self, withdrawals: Withdrawals):
        pass

    @abstractmethod
    def deleteWithdrawals(self, id: str):
        pass
    
    @abstractmethod
    def getWithdrawalsStat(self):
        pass

    @abstractmethod
    def getWithdrawalsById(self, id: str):
        pass

    @abstractmethod
    def getWithdrawals(self):
        pass

    @abstractmethod
    def getWithdrawalsName(self):
        pass
    @abstractmethod
    def getWithdrawalsNameUser(self, username: str):
        pass

    @abstractmethod
    def getWithdrawalsNameById(self,id: str):
        pass

    @abstractmethod
    def getWithdrawalsStats(self):
        pass

    @abstractmethod
    def getWithdrawalUserStat(self,id:str):
        pass