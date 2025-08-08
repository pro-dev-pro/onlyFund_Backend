
import json
from model.MtAccounts.balancequity import BalancEquity
from repositories.MtAccounts.IBalanceEquityRepository import IBalanceEquityRepository
from dotenv import load_dotenv
from helpers.connectionDB import ConnectionDB
import os
import sys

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
    return{
            "id": obj.id,
            "login": str(obj.login),
            "max_Equity": str(obj.max_Equity),
            "min_Equity": str(obj.min_Equity),
            "balance": str(obj.balance),
            "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        } 

class BalanceEquityRepository(IBalanceEquityRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createBalancEquity(self, balancEquity: BalancEquity):
        session = self.cn.getSession()
        try:
            session.add(balancEquity)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating balance equity: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getBalancEquitys(self, login: str):
        session = self.cn.getSession()
        try:
            list = session.query(BalancEquity).filter(BalancEquity.login==login).order_by(BalancEquity.createdAt.asc()).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
