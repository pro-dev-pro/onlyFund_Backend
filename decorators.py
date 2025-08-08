from functools import wraps
from sqlalchemy.exc import SQLAlchemyError
from flask import g

def db_transaction(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with g.session.begin_nested():
            try:
                result = func(*args, **kwargs)
                g.session.commit()
                return result
            except SQLAlchemyError as e:
                
                print(f"Error during database operation: {e}")
                g.session.rollback()
                raise  
    return wrapper
