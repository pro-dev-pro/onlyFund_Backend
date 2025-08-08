from abc import ABC, abstractmethod
import datetime
from model.Kyc.kycs import Kyc


class IKycRepository(ABC):

    @abstractmethod
    def createKyc(self, kyc: Kyc):
        pass

    @abstractmethod
    def updateKyc(self, kyc: Kyc):
        pass

    @abstractmethod
    def aproveKyc(self, id: str):
        pass

    @abstractmethod
    def rejectKyc(self, id: str, reason: str):
        pass

    @abstractmethod
    def deleteKycs(self, id: str):
        pass

    @abstractmethod
    def getKycbyId(self, id: str):
        pass

    @abstractmethod
    def getKycs(self):
        pass

    @abstractmethod
    def getKycs(self, fromdate: datetime, todate: datetime):
        pass

    @abstractmethod
    def getKycStats(self):
        pass

    @abstractmethod
    def createdocFrontKyc(self, kyc: Kyc):
        pass

    @abstractmethod
    def createdocBackKyc(self, kyc: Kyc):
        pass

    @abstractmethod
    def createdocSelfieKyc(self, kyc: Kyc):
        pass
