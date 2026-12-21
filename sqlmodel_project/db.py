from . import model

from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.engine import URL

postgres_url = URL.create(
    drivername="postgresql+psycopg",
    username="shivam_tyagi",
    password="Muniraj@2006",
    host="localhost",
    port=5432,
    database="mydatabase"
)

engine = create_engine(postgres_url, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

if __name__ == "__main__":
    create_db_and_tables()    
