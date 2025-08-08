from email.mime.base import MIMEBase
from dotenv import load_dotenv
import os
import sys

from handlers.Encrypt import EncryptUtil
from helpers.connectionDB import ConnectionDB
from model.Smtps.smtpConfig import SmtpConfig
from repositories.Smtps.SmtpRepository import SmtpRepository
from services.smtp.smtpService import SmtpService

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class NotificationService:

    def __init__(
        self,
        type=None,
        subject=None,
        object=None,
    ):

        self.type: str = type
        self.subject: str = subject
        self.object: any = object
        self.cn = ConnectionDB()

    def buildPublish(self):

        if self.type == "smtp" and self.subject == "welcomedash":
            return self.smtpPublish()
        if self.type == "smtp" and self.subject == "welcome":
            return self.welcomeDash()
        if self.type == "smtp" and self.subject == "reset":
            return self.reset()

    def smtpPublish(self):
        smtpRepository = SmtpRepository()
        session = self.cn.getSession()
        try:
            encrypt = EncryptUtil()
            smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()
            password = encrypt.decode_base64(smtpConfig.password)
            smtpService = SmtpService(
                "System Credentials",
                self.object["mail"],
                None,
                smtpConfig.server,
                smtpConfig.login,
                password,
                smtpConfig.port,
            )
            body = smtpService.buildBody("welcomedash", self.object["obj"])
            smtpService.send_mail(body)
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def welcomeDash(self):
        smtpRepository = SmtpRepository()
        encrypt = EncryptUtil()
        session = self.cn.getSession()
        try:
            smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()
            password = encrypt.decode_base64(smtpConfig.password)
            smtpService = SmtpService(
                "System Credentials",
                self.object["mail"],
                None,
                smtpConfig.server,
                smtpConfig.login,
                password,
                smtpConfig.port,
            )
            body = smtpService.buildBody("welcome", self.object["obj"])
            smtpService.send_mail(body)
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def reset(self):
        smtpRepository = SmtpRepository()
        encrypt = EncryptUtil()
        session = self.cn.getSession()
        try:
            smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()
            password = encrypt.decode_base64(smtpConfig.password)
            smtpService = SmtpService(
                "Reset Dashboard Credentials",
                self.object["mail"],
                None,
                smtpConfig.server,
                smtpConfig.login,
                password,
                smtpConfig.port,
            )
            body = smtpService.buildBody("reset", self.object["obj"])
            smtpService.send_mail(body)
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)
