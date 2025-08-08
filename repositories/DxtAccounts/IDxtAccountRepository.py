from abc import ABC, abstractmethod

from model.DxtAccounts.dxtAccounts import DxtAccounts

class IDxtAccountRepository(ABC):

    @abstractmethod
    def createDxtAccount(self, dxtAccounts: DxtAccounts):
        pass

    @abstractmethod
    def updateDxtAccount(self, dxtAccounts: DxtAccounts):
        pass

    @abstractmethod
    def deleteDxtAccounts(self, id: str):
        pass

    @abstractmethod
    def getDxtAccountbyId(self, id: str):
        pass
    
    @abstractmethod
    def getDxtAccountbyLogin(self, login: str):
        pass

    @abstractmethod
    def getDxtAccountsbyUserId(self, id: str):
        pass
    
    @abstractmethod
    def getDxtAccountbyUserId(self, id: str, isJson: bool):
        pass

    @abstractmethod
    def getDxtAccounts(self):
        pass

    @abstractmethod
    def getDxtAccountsbyUsername(self, username: str):
        pass

