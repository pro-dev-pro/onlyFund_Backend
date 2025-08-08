from abc import ABC, abstractmethod
from model.Setting.setting import Settings


class ISettingRepository(ABC):

    @abstractmethod
    def createSetting(self, setting: Settings):
        pass

    @abstractmethod
    def updateSetting(self, setting: Settings):
        pass

    @abstractmethod
    def deleteSetting(self, id: str):
        pass

    @abstractmethod
    def getSettingbyId(self, id: str):
        pass

    @abstractmethod
    def getSettings(self):
        pass

    @abstractmethod
    def getSettingsbyProperty(self, prop: str):
        pass

    @abstractmethod
    def getSettingbyModule(self, module: str):
        pass
