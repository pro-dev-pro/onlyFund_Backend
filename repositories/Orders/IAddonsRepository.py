from abc import ABC, abstractmethod
from model.Orders.addons import Addons


class IAddonsRepository(ABC):

    @abstractmethod
    def createAddon(self, addon: Addons):
        pass

    @abstractmethod
    def updateAddon(self, addon: Addons):
        pass

    @abstractmethod
    def deleteAddons(self, id: str):
        pass

    @abstractmethod
    def getAddonById(self, id: str):
        pass

    @abstractmethod
    def getAddons(self):
        pass
