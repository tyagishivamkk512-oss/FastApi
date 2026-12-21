from sqlmodel import SQLModel, Session, select
from . import model
from .db import engine

def create_animals():
    animal1 = model.animal(name="Buddy", species="rat", age=3)
    animal2 = model.animal(name="Whiskers", species="rabbit", age=5)
    animal3 = model.animal(name="Charlie", species="Dog", age=2)
    animal4 = model.animal(name="Luna", species="Cat", age=4)
    animal5 = model.animal(name="Max", species="cow", age=1) 

    session = Session(engine)
    session.add(animal1,animal2,animal3,animal4,animal5)
    session.commit()

    session.close()

def select_heroes():
    with Session(engine) as session:
        statement = select(model.animal)
        results = session.exec(statement)
        for ani in results:
            print(ani)