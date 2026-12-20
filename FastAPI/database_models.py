from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float

Base = declarative_base()


## This to align with the alchemy table schema for our db tables
class Product(Base):

    __tablename__ = "product"  ## Create the table
    id = Column(Integer, primary_key=True, index= True)
    name = Column(String)
    description=Column(String)
    price=Column(Float)
    quantity = Column(Integer)


