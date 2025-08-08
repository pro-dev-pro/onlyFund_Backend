from abc import ABC, abstractmethod
from model.Branding.branding import Branding



class IBrandingRepository(ABC):

    @abstractmethod
    def createBranding(self, branding: Branding):
        pass

    @abstractmethod
    def updateBranding(self, branding: Branding):
        pass

    @abstractmethod
    def deleteBranding(self, id: str):
        pass

    @abstractmethod
    def getBrandingbyId(self, id: str):
        pass

    @abstractmethod
    def getBrandingDefault(self):
        pass

    @abstractmethod
    def getBrandings(self):
        pass
