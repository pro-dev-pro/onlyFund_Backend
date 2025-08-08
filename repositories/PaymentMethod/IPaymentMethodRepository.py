from abc import ABC, abstractmethod
from model.PaymentMethods.paymentMethod import PaymentMethod


class IPaymentMethodRepository(ABC):

    @abstractmethod
    def createPaymentMethod(self, paymentMethod: PaymentMethod):
        pass

    @abstractmethod
    def updatePaymentMethod(self, paymentMethod: PaymentMethod):
        pass

    @abstractmethod
    def deletePaymentMethods(self, id: str):
        pass

    @abstractmethod
    def getPaymentMethodbyId(self, id: str):
        pass

    @abstractmethod
    def getPaymentMethods(self):
        pass

    @abstractmethod
    def getPaymentMethodDefaultCrypto(self):
        pass

    @abstractmethod
    def getPaymentMethodDefaultFiat(self):
        pass

    


