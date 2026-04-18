from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

 # connecting to the data base postgresql
db_url = "postgresql://postgres:Longliving12@localhost:5432/onex"
engine = create_engine(db_url)
session = sessionmaker(autocommit = False, autoflush= True, bind = engine)