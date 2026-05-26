from sqlalchemy.orm import Session
from sqlalchemy.dialects.postgresql import UUID  # El tipo de dato específico de Postgres


class DeleteRepository:
    

    def __init__(self, session: Session):
            self.session = session

    