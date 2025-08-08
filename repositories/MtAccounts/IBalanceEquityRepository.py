from abc import ABC, abstractmethod
from model.MtAccounts.balancequity import BalancEquity

class IBalanceEquityRepository(ABC):

    
    @abstractmethod
    def createBalancEquity(self, balancEquity: BalancEquity):
        pass

    @abstractmethod
    def getBalancEquitys(self, login: str):
        pass


