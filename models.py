from sqlmodel import Field, Relationship, SQLModel
from typing import List, Optional
from sqlalchemy import CheckConstraint
from enum import Enum

class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

# Base Models
class PersonBase(SQLModel):
    name: str = Field(index=True)

class TaskBase(SQLModel):
    name: str
    description: Optional[str] = Field(default=None)
    priority: str = Field(default="medium") 
    
# Database Schemas
class Person(PersonBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tasks: List["Task"] = Relationship(back_populates="person")

class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    person: Person = Relationship(back_populates="tasks")
    person_id: int = Field(foreign_key="person.id") # Every task must be linked to a person

    __table_args__ = (
        CheckConstraint("priority IN ('low', 'medium', 'high')", name="check_priority"),
    )

class TaskCreate(TaskBase):
    person_id: int

class PersonCreate(PersonBase):
    pass

class TaskRead(SQLModel):
    # use 'alias' to rename field: db shows 'name', JSON will show 'taskName'
    name: str = Field(serialization_alias="taskName")
    description: str
    priority: str
    id: int

class PersonRead(SQLModel):
    name: str = Field(serialization_alias="personName")
    id: int
    
    tasks: List[TaskRead] # validate the list of tasks using TaskRead schema

# wrap it as {"taskData": [stuff] }
class TaskBoardResponse(SQLModel):
    taskData: List[PersonRead]