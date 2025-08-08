import datetime
from model.Users.users import Users
from model.Kyc.kycs import Kyc
import json
from dotenv import load_dotenv
from sqlalchemy import func, update
from helpers.connectionDB import ConnectionDB
import os
import sys
from repositories.Kyc.IKycRepository import IKycRepository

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
        "document": obj.document,
        "doc_front": obj.doc_front,
        "doc_back": obj.doc_back,
        "doc_bil": obj.doc_bil,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
        "userId ": obj.userId,
    }


def to_list_withname(obj, name: str):
    return {
        "id": obj.id,
        "username": name,
        "document": obj.document,
        "userId ": obj.userId,
        "isAproved": obj.isAproved,
        "isRejected": obj.isRejected,
        "rejectReason": obj.rejectReason,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


class KycRepository(IKycRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createKyc(self, kyc: Kyc):
        session = self.cn.getSession()
        try:
            session.add(kyc)
            session.commit()
            kyc = session.query(Kyc).filter_by(userId=kyc.userId).first()
            return kyc.id
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateKyc(self, kyc: Kyc):
        session = self.cn.getSession()
        try:
            old_kyc = session.query(Kyc).filter_by(id=kyc.id).first()
            old_kyc.document = kyc.document
            old_kyc.doc_front = kyc.doc_front
            old_kyc.doc_back = kyc.doc_back
            old_kyc.doc_selfie = kyc.doc_selfie
            old_kyc.doc_bill = kyc.doc_bill
            old_kyc.isAproved = kyc.isAproved
            old_kyc.isRejected = kyc.isRejected
            old_kyc.rejectReason = kyc.rejectReason

            old_kyc.updatedBy = kyc.updatedBy
            old_kyc.updatedAt = func.now()
            old_kyc.isActive = kyc.isActive
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error upadting KYC: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def createdocFrontKyc(self, kyc: Kyc):
        session = self.cn.getSession()
        try:
            old_kyc = session.query(Kyc).filter_by(id=kyc.id).first()
            old_kyc.doc_front = kyc.doc_front
            old_kyc.updatedBy = kyc.updatedBy
            old_kyc.updatedAt = func.now()

            session.commit()
            return kyc.id
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def createdocBackKyc(self, kyc: Kyc):
        session = self.cn.getSession()
        try:
            old_kyc = session.query(Kyc).filter_by(id=kyc.id).first()
            old_kyc.doc_back = kyc.doc_back
            old_kyc.updatedBy = kyc.updatedBy
            old_kyc.updatedAt = func.now()

            session.commit()
            return kyc.id
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def createdocSelfieKyc(self, kyc: Kyc):
        session = self.cn.getSession()
        try:
            old_kyc = session.query(Kyc).filter_by(id=kyc.id).first()
            old_kyc.doc_selfie = kyc.doc_selfie
            old_kyc.updatedBy = kyc.updatedBy
            old_kyc.updatedAt = func.now()

            session.commit()
            return kyc.id
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def createdocBill(self, kyc: Kyc):
        session = self.cn.getSession()
        try:
            old_kyc = session.query(Kyc).filter_by(id=kyc.id).first()
            old_kyc.doc_bill = kyc.doc_bill
            old_kyc.updatedBy = kyc.updatedBy
            old_kyc.updatedAt = func.now()

            session.commit()
            return kyc.id
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def aproveKyc(self, id: str):
        session = self.cn.getSession()
        try:
            query = update(Kyc).where(Kyc.id == id)
            query = query.values(isAproved=True)
            query = query.values(isRejected=False)

            session.execute(query)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error approving KYC: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def rejectKyc(self, id: str, reason: str):
        session = self.cn.getSession()
        try:
            query = update(Kyc).where(Kyc.id == id)
            query = query.values(isRejected=True)
            query = query.values(isAproved=False)
            query = query.values(rejectReason=reason)

            session.execute(query)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error rejecting KYC: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteKycs(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Kyc).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting KYC: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getKycbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Kyc).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getKycs(self):
        session = self.cn.getSession()
        try:
            list = session.query(Kyc).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getKycsFiltered(self, fromdate: datetime, todate: datetime):
        session = self.cn.getSession()
        try:
            list = session.query(Kyc).filter(Kyc.updatedAt.between(fromdate, todate)).all()
            kycList = []
            for kyc in list:
                currentUser = session.query(Users).filter_by(id=kyc.userId).first()
                kycList.append(
                    to_list_withname(
                        kyc, currentUser.given_name + " " + currentUser.family_name
                    )
                )
            json_array_string = json.dumps(kycList)
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getKycName(self):
        session = self.cn.getSession()
        try:
            list = session.query(Kyc).all()
            kycList = []
            for kyc in list:
                currentUser = session.query(Users).filter_by(id=kyc.userId).first()
                kycList.append(
                    to_list_withname(
                        kyc, currentUser.given_name + " " + currentUser.family_name
                    )
                )
            json_array_string = json.dumps(kycList)
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getKycStats(self):
        session = self.cn.getSession()
        try:
            requested = (
                session.query(func.count(Kyc.id).label("quantity"))
                .filter(Kyc.isAproved == False, Kyc.isRejected == False)
                .first()
                .quantity
            )

            rejected = (
                session.query(func.count(Kyc.id).label("quantity"))
                .filter(Kyc.isRejected == True)
                .first()
                .quantity
            )
            approved = (
                session.query(func.count(Kyc.id).label("quantity"))
                .filter(Kyc.isAproved == True)
                .first()
                .quantity
            )
            return {
                "requested": requested,
                "rejected": rejected,
                "approved": approved,
            }
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
