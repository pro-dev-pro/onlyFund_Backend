from model.Transactions.transactions import Transactions

import json

from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from repositories.Transactions.ITransactionsRepository import ITransactionsRepository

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
    return {"id": obj.id, "avaibleBalance": obj.avaibleBalance, "request_amount": obj.request_amount, "description": obj.description, "createdBy": obj.createdBy, "updatedBy": obj.updatedBy, "createdAt": obj.createdAt.strftime("%Y-%m-%d"), "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"), "mtAccountId": obj.mtAccountId, "transactionStatusId": obj.transactionStatusId, "transactionTypeId": obj.transactionTypeId}

class TransactionsRepository(ITransactionsRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createTransaction(self, transaction: Transactions):
        session = self.cn.getSession()
        try:
            session.add(transaction)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating transaction: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    
    def updateTransaction(self, transaction: Transactions):
        session = self.cn.getSession()
        try:
            old_transaction = session.query(Transactions).filter_by(id=transaction.id).first()
            old_transaction.description = transaction.description
            old_transaction.avaibleBalance = transaction.avaibleBalance
            old_transaction.request_amount = transaction.request_amount
            old_transaction.transactionStatusId = transaction.transactionStatusId
            old_transaction.transactionTypeId = transaction.transactionTypeId
            old_transaction.mtAccountId = transaction.mtAccountId
            old_transaction.updatedBy = transaction.updatedBy
            old_transaction.updatedAt = func.now()
            old_transaction.isActive = transaction.isActive
            session.commit()
            return old_transaction
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def deleteTransactions(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Transactions).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting transaction: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def getTransactionbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Transactions).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def getTransactions(self):
        session = self.cn.getSession()
        try:
            list = session.query(Transactions).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)