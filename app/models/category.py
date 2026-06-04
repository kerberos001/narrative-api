import uuid

from sqlalchemy import Column, String, Integer, Text, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.db.base import Base


class Category(Base):

    __tablename__ = "category"

    id = Column(Integer, primary_key=True)

    type = Column(String(30), nullable=False)

    parent_type = Column(String(30), nullable=True)

    name = Column(Text)

    description = Column(Text)
