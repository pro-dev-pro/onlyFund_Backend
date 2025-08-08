import datetime
from model.Memberships.membershipType import MembershipType
from model.PriceRates.priceRates import PriceRates

import json

from dotenv import load_dotenv
from sqlalchemy import asc, func
from helpers.connectionDB import ConnectionDB
import os
import sys

from repositories.PriceRates.IPriceRatesRepository import IPriceRatesRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


def to_list_json(obj):
    return {
        "id": obj.id,
        "account_size": str(obj.account_size),
        "price": str(obj.price),
        "membershipTypeId": obj.membershipTypeId,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "isActive": obj.isActive,
    }


def to_listwname_json(obj):
    return {
        "id": obj['id'],
        "account_size": str(obj['account_size']),
        "price": str(obj['price']),
        "membershipName": obj['membershipName'],
        "createdBy": obj['createdBy'],
        "updatedBy": obj['updatedBy'],
        "createdAt": obj['createdAt'],
        "updatedAt": obj['updatedAt'],
        "isActive": obj['isActive'],
    }


class PriceRatesRepository(IPriceRatesRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createPriceRate(self, priceRate: PriceRates):
        session = self.cn.getSession()
        try:
            session.add(priceRate)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updatePriceRate(self, priceRate: PriceRates):
        session = self.cn.getSession()
        try:
            old_priceRate = session.query(PriceRates).filter_by(id=priceRate.id).first()
            old_priceRate.account_size = priceRate.account_size
            old_priceRate.price = priceRate.price
            old_priceRate.updatedBy = priceRate.updatedBy
            old_priceRate.updatedAt = func.now()
            old_priceRate.isActive = priceRate.isActive
            session.commit()
            return old_priceRate
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deletePriceRates(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(PriceRates).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPriceRatebyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(PriceRates).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPriceRatebyType(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(PriceRates).filter_by(membershipTypeId=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getallPriceRatebyType(self, id: str):
        session = self.cn.getSession()
        try:
            list = (
                session.query(PriceRates)
                .filter_by(membershipTypeId=id)
                .order_by(asc(PriceRates.account_size))
                .all()
            )
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPriceRates(self):
        session = self.cn.getSession()
        try:
            list = session.query(PriceRates).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPriceRatesWithMemName(self):
        session = self.cn.getSession()
        try:
            list = session.query(PriceRates).all()
            ratesList = []
            for price in list:
                memname = (
                    session.query(MembershipType)
                    .filter_by(id=price.membershipTypeId)
                    .first()
                )
                rates = {
                    "id": price.id,
                    "account_size": str(price.account_size),
                    "price": str(price.price),
                    "membershipName": memname.type,
                    "createdBy": price.createdBy,
                    "updatedBy": price.updatedBy,
                    "createdAt": price.createdAt.strftime("%Y-%m-%d"),
                    "updatedAt": price.updatedAt.strftime("%Y-%m-%d"),
                    "isActive": price.isActive,
                }
                ratesList.append(rates)
            json_array_string = json.dumps(
                [to_listwname_json(obj) for obj in ratesList]
            )
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPriceRatesWithMemNameFilter(self, fromdate: datetime, todate: datetime):
        session = self.cn.getSession()
        try:
            list = (
                session.query(PriceRates)
                .filter(PriceRates.updatedAt.between(fromdate, todate))
                .all()
            )
            ratesList = []
            for price in list:
                memname = session.query(MembershipType).filter_by(id=id).first()
                rates = {
                    "id": price.id,
                    "account_size": str(price.account_size),
                    "price": str(price.price),
                    "membershipName": memname.type,
                    "createdBy": price.createdBy,
                    "updatedBy": price.updatedBy,
                    "createdAt": price.createdAt.strftime("%Y-%m-%d"),
                    "updatedAt": price.updatedAt.strftime("%Y-%m-%d"),
                    "isActive": price.isActive,
                }
                ratesList.append(rates)
            json_array_string = json.dumps(
                [to_listwname_json(obj) for obj in ratesList]
            )
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
