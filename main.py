from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import select, Session, SQLModel
from db import engine, get_session
from models import Person, Task, TaskRead, TaskCreate, TaskBoardResponse, PersonCreate, PersonRead
from fastapi.middleware.cors import CORSMiddleware

SQLModel.metadata.create_all(engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://10.0.0.40:5173"], # Allows specific origins
    allow_credentials=True,         # Allows cookies to be sent with requests
    allow_methods=["*"],            # Allows all methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],            # Allows all headers
)

@app.get("/tasks", response_model=TaskBoardResponse)
def get_dashboard(session: Session = Depends(get_session)):
    people = session.exec(select(Person)).all()
    return {"taskData": people}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, session: Session = Depends(get_session)):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    session.delete(task)
    session.commit()
    
    return {"ok": True}

@app.post("/tasks", response_model=TaskRead)
def create_task(task: TaskCreate, session: Session = Depends(get_session)):
    # check if the person exists
    person = session.get(Person, task.person_id)
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    
    db_task = Task.model_validate(task)
    session.add(db_task)
    session.commit()
    session.refresh(db_task) # fetch new id that database generated
    return db_task

@app.post("/people", response_model=PersonRead)
def create_person(person: PersonCreate, session: Session = Depends(get_session)):
    db_person = Person.model_validate(person)
    session.add(db_person)
    session.commit()
    session.refresh(db_person) # fetch new id that database generated
    return db_person

@app.delete("/people/{person_id}")
def delete_person(person_id: int, session: Session = Depends(get_session)):
    person = session.get(Person, person_id)
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    
    session.delete(person)
    session.commit()
    
    return {"ok": True}

"""
Data Model

PERSON table
- primary key: person_id
- string: person
TASK table
- primary key: task_id
- foreign key: person_id
- string: taskName
- string: description
- string: priority 
  CHECK (priority IN ('low', 'medium', 'high'))

  
Enforce foreign keys: PRAGMA foreign_keys = ON;
"""