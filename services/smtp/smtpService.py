from email.mime.base import MIMEBase
from dotenv import load_dotenv
import os
import sys
from smtplib import SMTP
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email import encoders

from helpers.connectionDB import ConnectionDB
from repositories.CertificateTemplate.ChallengeCerficateRepository import (
    ChallengeCerficateRepository,
)
from repositories.EmailTemplate.EmailTemplateRepository import EmailTemplateRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class SmtpService:

    def __init__(
        self,
        subject=None,
        recipients=None,
        cc=None,
        server=None,
        login=None,
        password=None,
        port=None,
    ):

        self.smtp_server: str = server
        self.smtp_login: int = login
        self.smtp_password: str = password
        self.smtp_port: int = port

        self.recipients = recipients
        self.cc = cc
        self.subject = subject
        self.cn = ConnectionDB()

    def buildAttach(self, template: str, replaceable: [str]):
        challengeCerficateRepository = ChallengeCerficateRepository()
        session = self.cn.getSession()
        try:
            if template == "withdrawals":
                body = challengeCerficateRepository.getChallengeCerficatebyName(
                    "withdrawals"
                ).template
                body = body.replace("{{qrcode}}", replaceable[0])
                body = body.replace("{{nombre}}", replaceable[1])
                body = body.replace("{{total}}", replaceable[2])
                body = body.replace("{{date}}", replaceable[3])
                return body
        except Exception as e:
            session.rollback()
            print(f"Error creating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def buildBody(self, template: str, replaceable: [str]):
        session = self.cn.getSession()
        try:
            emailTemplateRepository = EmailTemplateRepository()

            if template == "ticket":
                body = emailTemplateRepository.getEmailTemplatebyName("ticket").template
                body = body.replace("{{username}}", replaceable[0])
                body = body.replace("{{data}}", replaceable[1])
                
                return body
            if template == "kycapprove":
                body = emailTemplateRepository.getEmailTemplatebyName("kycapprove").template
                body = body.replace("{{name}}", replaceable[0])
                body = body.replace("{{date}}", replaceable[1])
                
                return body
            if template == "kycreject":
                body = emailTemplateRepository.getEmailTemplatebyName("kycreject").template
                body = body.replace("{{name}}", replaceable[0])
                body = body.replace("{{date}}", replaceable[1])
                body = body.replace("{{reason}}", replaceable[2])
                
                return body
            if template == "confirm":
                body = emailTemplateRepository.getEmailTemplatebyName("confirm").template
                body = body.replace("{{cia}}", replaceable[0])
                body = body.replace("{{code}}", replaceable[1])
                body = body.replace("{{url}}", replaceable[2] + "/confirm")
                return body
            if template == "welcome":
                body = emailTemplateRepository.getEmailTemplatebyName("welcome").template
                body = body.replace("{{dash_login}}", replaceable[0])
                body = body.replace("{{dash_pass}}", replaceable[1])
                body = body.replace("{{server}}", replaceable[2])
                body = body.replace("{{login}}", replaceable[3])
                body = body.replace("{{password}}", replaceable[4])
                return body
            if template == "welcomedash":
                body = emailTemplateRepository.getEmailTemplatebyName(
                    "welcomedash"
                ).template
                body = body.replace("{{dash_login}}", replaceable[0])
                body = body.replace("{{dash_pass}}", replaceable[1])
                body = body.replace("{{firstname}}", replaceable[2])
                body = body.replace("{{lastname}}", replaceable[3])
                return body
            if template == "resend":
                body = emailTemplateRepository.getEmailTemplatebyName("resend").template
                body = body.replace("{{server}}", replaceable[0])
                body = body.replace("{{credentials}}", replaceable[1])
                return body
            if template == "invoice":
                body = emailTemplateRepository.getEmailTemplatebyName("invoice").template
                #body = body.replace("{{cia}}", replaceable[0])
                #body = body.replace("{{orderid}}", replaceable[1])
                #body = body.replace("{{date}}", replaceable[2])
                body = body.replace("{{clientname}}", replaceable[3])
                #body = body.replace("{{clienemail}}", replaceable[4])
                body = body.replace("{{item}}", replaceable[5])
                body = body.replace("{{qty}}", replaceable[6])
                body = body.replace("{{ammount}}", replaceable[7])
                #body = body.replace("{{sub}}", replaceable[8])
                #body = body.replace("{{tax}}", replaceable[9])
                body = body.replace("{{total}}", replaceable[10])

                return body

            if template == "disable":
                body = emailTemplateRepository.getEmailTemplatebyName("disable").template
                body = body.replace("{{username}}", replaceable[0])
                body = body.replace("{{razon}}", replaceable[1])

                return body
            if template == "challege":
                body = emailTemplateRepository.getEmailTemplatebyName("challege").template
                body = body.replace("{{username}}", replaceable[0])
                body = body.replace("{{challengeName}}", replaceable[1])

                return body
            if template == "request":
                body = emailTemplateRepository.getEmailTemplatebyName("request").template
                body = body.replace("{{ticket}}", replaceable[0])
                body = body.replace("{{username}}", replaceable[1])
                body = body.replace("{{subject}}", replaceable[2])
                return body
            if template == "announcement":
                body = emailTemplateRepository.getEmailTemplatebyName(
                    "announcement"
                ).template
                body = body.replace("{{username}}", replaceable[0])
                body = body.replace("{{data}}", replaceable[1])

                return body

            if template == "reset":
                body = emailTemplateRepository.getEmailTemplatebyName("reset").template
                body = body.replace("{{firstname}}", replaceable[0])
                body = body.replace("{{username}}", replaceable[1])
                body = body.replace("{{password}}", replaceable[2])
                
                return body
        except Exception as e:
            session.rollback()
            print(f"Error creating coupon: {e}")
            return False
        finally:
            self.cn.closeSession(session)



    def send_mail(self, body):

        smtp = SMTP(self.smtp_server, self.smtp_port)
        smtp.starttls()
        smtp.login(self.smtp_login, self.smtp_password)
        message = MIMEMultipart()
        message["From"] = self.smtp_login
        message["To"] = self.recipients
        message["Cc"] = ""
        message["Subject"] = self.subject

        message.attach(MIMEText(body, "html"))

        smtp.sendmail(self.smtp_login, self.recipients, message.as_string())
        smtp.quit()
        return True

    def send_mail_withAttch(self, body: str, attach: any):
        smtp = SMTP(self.smtp_server, self.smtp_port)
        smtp.starttls()
        smtp.login(self.smtp_login, self.smtp_password)
        message = MIMEMultipart()
        message["From"] = self.smtp_login
        message["To"] = self.recipients
        message["Cc"] = ""
        message["Subject"] = self.subject
        message.attach(MIMEText(body, "html"))
        attachment = MIMEBase("application", "octet-stream")
        attachment.set_payload(attach)
        encoders.encode_base64(attachment)
        attachment.add_header("Content-Disposition", "attachment", filename="certificate.pdf")
        message.attach(attachment)

        smtp.sendmail(self.smtp_login, self.recipients, message.as_string())
        smtp.quit()
        return True
