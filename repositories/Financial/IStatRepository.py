from abc import ABC, abstractmethod

class IStatRepository(ABC):

    @abstractmethod
    def getFinancialStats(self):
        pass