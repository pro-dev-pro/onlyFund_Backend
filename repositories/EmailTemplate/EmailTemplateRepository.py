import datetime
from model.EmailTemplates.emailTemplate import EmailTemplate
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
from repositories.EmailTemplate.IEmailTemplateRepository import IEmailTemplateRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35  
# engine.pool_preheat = True
# engine.pool_timeout = 300 

# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session(expire_on_commit=False)

def to_list_json(obj):
    return {
        "id": obj.id,
        "templateName": obj.templateName,
        "type": obj.type,
        "language": obj.language,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


class EmailTemplateRepository(IEmailTemplateRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createEmailTemplate(self, emailTemplate: EmailTemplate):
        session = self.cn.getSession()
        try:
            session.add(emailTemplate)
            session.commit()
            result = session.query(EmailTemplate).filter_by(templateName=emailTemplate.templateName).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateEmailTemplate(self, emailTemplate: EmailTemplate):
        session = self.cn.getSession()
        try:
            old_emailTemplate = session.query(EmailTemplate).filter_by(id=emailTemplate.id).first()
            old_emailTemplate.templateName = emailTemplate.templateName
            old_emailTemplate.template = emailTemplate.template
            old_emailTemplate.language = emailTemplate.language
            old_emailTemplate.updatedBy = emailTemplate.updatedBy
            old_emailTemplate.updatedAt = func.now()
            old_emailTemplate.isActive = emailTemplate.isActive
            session.commit()
            return emailTemplate.id
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteEmailTemplates(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(EmailTemplate).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting email template: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getEmailTemplatebyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(EmailTemplate).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def getEmailTemplatebyName(self, name: str):
        session = self.cn.getSession()
        try:
            result = session.query(EmailTemplate).filter_by(templateName=name).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getEmailTemplates(self):
        session = self.cn.getSession()
        try:
            list = session.query(EmailTemplate).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
