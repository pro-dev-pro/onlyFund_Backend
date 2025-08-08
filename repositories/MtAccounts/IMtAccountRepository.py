from abc import ABC, abstractmethod

from model.MtAccounts.mtAccounts import MtAccounts



class IMtAccountRepository(ABC):

    @abstractmethod
    def createMtAccount(self, mtAccount: MtAccounts):
        pass

    @abstractmethod
    def updateMtAccount(self, mtAccount: MtAccounts):
        pass

    @abstractmethod
    def deleteMtAccounts(self, id: str):
        pass

    @abstractmethod
    def getMtAccountbyId(self, id: str):
        pass
    
    @abstractmethod
    def getMtAccountbyLogin(self, login: str):
        pass

    @abstractmethod
    def getFundedAccountsByUser(self, username: str):
        pass
    
    @abstractmethod
    def getMtAccountsbyUserId(self, id: str):
        pass
    
    @abstractmethod
    def getMtAccountbyUserId(self, id: str, isJson: bool):
        pass

    @abstractmethod
    def getMtAccounts(self):
        pass

    @abstractmethod
    def getMtAccountsbyUsername(self, username: str):
        pass

