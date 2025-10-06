from sqlmodel import SQLModel, create_engine, Session

# SQLite file database
DATABASE_URL = "sqlite:///./language_learning.db"

# Engine setup
engine = create_engine(DATABASE_URL, echo=True)

# Function to create all tables
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

# Session generator
def get_session():
    with Session(engine) as session:
        yield session
