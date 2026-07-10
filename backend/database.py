from sqlmodel import SQLModel, create_engine, Session
from config import DATABASE_URL

engine = create_engine(DATABASE_URL, echo=True, connect_args={"check_same_thread":False}) #due to sqlite database but not necessary for postgreSQL

def create_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
#yield tells FastAPI:"Pause here. Give this session to the route. When the route is done, come back and finish cleaning up."

