from sqlmodel import create_engine, Session

db_url = "sqlite:///tasks.db"

engine = create_engine(db_url)

def get_session():
    with Session(engine) as session:
        yield session



"""How Depends works with get_session():
@app.post("/tasks", response_model=TaskRead)
def create_task(task_in: TaskCreate, session: Session = Depends(get_session)):

"""

"""
def get_connection():
    conn = sqlite3.connect(dbpath)
    conn.row_factory = sqlite3.Row  # access columns by name
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn
"""