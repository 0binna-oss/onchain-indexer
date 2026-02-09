from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker
from .models import Base

def get_db_session(db_url):
    engine = create_engine(db_url, echo=False)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    return Session() 