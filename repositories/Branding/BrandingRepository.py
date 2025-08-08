from model.Branding.branding import Branding
from handlers.Encrypt import EncryptUtil
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
from repositories.Branding.IBrandingRepository import IBrandingRepository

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
        "brandingName": obj.brandingName,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


class BrandingRepository(IBrandingRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createBranding(self, branding: Branding):
        session = self.cn.getSession()
        try:
            session.add(branding)
            session.commit()
            result = session.query(Branding).first()
            return result.id
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateBranding(self, branding: Branding, key: str):
        session = self.cn.getSession()
        try:
            old_branding = session.query(Branding).filter_by(id=branding.id).first()

            if key == "logo":
                old_branding.appLogo = branding.appLogo
            if key == "signin":
                old_branding.signInBck = branding.signInBck
            if key == "signup":
                old_branding.signUpBck = branding.signUpBck
            if key == "reset":
                old_branding.resetBck = branding.resetBck
            if key == "buybanner":
                old_branding.buyBannerBck = branding.buyBannerBck
            if key == "advertisementbanner":
                old_branding.advertisementBannerBck = branding.advertisementBannerBck
            else:
                old_branding.brandingName = branding.brandingName

            old_branding.updatedBy = branding.updatedBy
            old_branding.updatedAt = func.now()
            old_branding.isActive = branding.isActive
            session.commit()
            
            return branding.id
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteBranding(self, id: str):
        session = self.cn.getSession
        try:
            item = session.query(Branding).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting branding: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getBrandingbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Branding).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getBrandingDefault(self):
        session = self.cn.getSession()
        try:
            result = session.query(Branding).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getBrandings(self):
        session = self.cn.getSession()
        try:
            list = session.query(Branding).first()
            if list is None:
                json_array_string = json.dumps({})
                return json.loads(json_array_string)

            return {
                "brandingName": list.brandingName,
                "appLogoName": "appLogoName.svg",
                "signInBckName": "signInBckName.png",
                "signUpBckName": "signUpBckName.png",
                "advertisementBannerBckName": "advertisementBannerBckName.png",
                "buyBannerBckName": "buyBannerBckName.png",
                "resetBckName": "resetBckName.png",
            }
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)