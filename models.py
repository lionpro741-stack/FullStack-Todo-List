from flask_sqlalchemy.session import Session
from sqlalchemy import create_engine, Column, Integer, String, PrimaryKeyConstraint, Boolean, Float
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.testing.plugin.plugin_base import engines

Base = declarative_base()
engine = create_engine("sqlite:///test.db")
SessionLocal = sessionmaker(bind=engine)


class Task(Base):
    __tablename__ = "task"

    id = Column(Integer,primary_key=True)
    description = Column(String,default="Купить молоко")