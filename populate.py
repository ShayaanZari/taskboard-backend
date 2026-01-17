from sqlmodel import Session, select
from db import engine
from models import Person, Task

def populate_db():
    with Session(engine) as session:
        # --- 1. Create the People ---
        # We can set specific IDs if we want, or let the DB auto-increment.
        # Your JSON example had specific IDs for people (123, 231).
        snowy = Person(name="snowy", id=123)
        oshi = Person(name="oshi", id=231)

        # --- 2. Create the Tasks ---
        # Note: Task IDs must be unique across the WHOLE table in a database.
        # Your JSON had duplicate IDs (1, 2 for snowy; 1, 2 for oshi). 
        # In a real DB, these need to be unique (1, 2, 3, 4).
        
        # Method A: Create tasks and attach them to the person object
        t1 = Task(name="clean litter box", description="make sure to clean extra", priority="low")
        t2 = Task(name="eat", description="", priority="high")
        
        # "Magic" Link: Adding them to the list automatically sets person_id!
        snowy.tasks = [t1, t2]

        # Method B: Create tasks and manually set the person_id
        t3 = Task(name="clean water bowl", description="", priority="medium", person_id=oshi.id)
        t4 = Task(name="eat", description="", priority="high", person_id=oshi.id)

        # --- 3. Add to Session and Commit ---
        session.add(snowy)
        session.add(oshi)
        
        # We also need to add tasks created via Method B explicitly
        session.add(t3)
        session.add(t4)

        session.commit()
        print("Database populated successfully!")

if __name__ == "__main__":
    # Ensure tables exist before populating
    from sqlmodel import SQLModel
    SQLModel.metadata.create_all(engine)
    
    populate_db()
