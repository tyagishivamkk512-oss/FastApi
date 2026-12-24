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
        #anima = results.all()  this will give you a list of all the animals in the database
        #print(anima)

def select_animals_by_age():
    with Session(engine) as session:
        statement = select(model.animal).where(
            model.animal.age > 3
        )
        results = session.exec(statement)

        for ani in results:
            print(ani)
        #we can use multiple operators to filter the data, for example we can use and_ or or_ operators to filter the data based on multiple conditions

def select_one_animal():
    with Session(engine) as session:
        statement = select(model.animal).where(
            model.animal.age == 3
        )

        result = session.exec(statement).one()

        print(result)
    #this will give you error if there is no animal with age 3 or if there are multiple animals with age 3, so we can use one_or_none() method to get the result or None if there is no animal with age 3
    #we can use first() method to get the first animal with age 3 or None if there is no animal with age 3

def get_animal():
    with Session(engine) as session:
        animal = session.get(model.animal, 1)

        print(animal)
    #this will give you the animal with id 1 or None if there is no animal with id 1

def select_animals_with_limit_offset():
    with Session(engine) as session:
        statement = (
            select(model.animal)
            .offset(2)
            .limit(2)
        )

        results = session.exec(statement)

        for ani in results:
            print(ani)
    #this will give you the animals with offset 2 and limit 2, so it will give you the 3rd and 4th animal in the database

def update_animal():
    with Session(engine) as session:
        animal = session.get(model.animal, 1)

        if animal:
            animal.name = "Rocky"
            animal.species = "Dog"
            animal.age = 4

            session.add(animal)
            session.commit()
            session.refresh(animal)

            print("Animal updated:", animal)
        else:
            print("Animal not found")
    #this will update the animal with id 1 if it exists, otherwise it will print "Animal not found"

def delete_animal():
    with Session(engine) as session:

        animal = session.get(model.animal, 1)

        if animal:
            session.delete(animal)

            session.commit()

            print("Deleted animal:", animal)

            deleted_animal = session.get(model.animal, 1)

            if deleted_animal is None:
                print("Deletion confirmed: Animal not found in database.")
            else:
                print("Animal still exists:", deleted_animal)

        else:
            print("Animal not found")