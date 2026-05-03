import os

class Config:
    SECRET_KEY = os.environ.get("DATABASE_URL", "secret")

    db_url = os.environ.get("postgresql://notesdb_ma4e_user:NP0h1sSTR3qP01ylQZivhE6SzxAmumya@dpg-d7r69of7f7vs73cp33pg-a/notesdb_ma4e")

    if db_url and db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)

    SQLALCHEMY_DATABASE_URI = db_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False