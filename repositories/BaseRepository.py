from sqlalchemy.exc import SQLAlchemyError

class BaseRepository:
    def __init__(self, session_factory):
        self.session_factory = session_factory

    def get_session(self):
        session = self.session_factory()
        try:
            yield session
        finally:
            session.close()

    def commit(self, session):
        try:
            session.commit()
        except SQLAlchemyError as e:
            session.rollback()


    def create(self, entity):
        with self.get_session() as session:
            session.add(entity)
            self.commit(session)

    def update(self, entity):
        with self.get_session() as session:
            session.merge(entity)
            self.commit(session)

    def delete(self, entity):
        with self.get_session() as session:
            session.delete(entity)
            self.commit(session)

    def get_by_id(self, entity_id):
        with self.get_session() as session:
            return session.query(self.entity_class).get(entity_id)
