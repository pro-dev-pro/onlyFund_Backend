from abc import ABC, abstractmethod
from model.EmailTemplates.emailTemplate import EmailTemplate


class IEmailTemplateRepository(ABC):

    @abstractmethod
    def createEmailTemplate(self, emailTemplate: EmailTemplate):
        pass

    @abstractmethod
    def updateEmailTemplate(self, emailTemplate: EmailTemplate):
        pass

    @abstractmethod
    def deleteEmailTemplates(self, id: str):
        pass

    @abstractmethod
    def getEmailTemplatebyId(self, id: str):
        pass
    
    @abstractmethod
    def getEmailTemplatebyName(self, name: str):
        pass

    @abstractmethod
    def getEmailTemplates(self):
        pass
