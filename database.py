

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-4f0c22db7b8f4d038fbff7d810f2bee3-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzcwNDIzNDYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRiZmZhLTJjMDEtN2U3Mi04NjRmLTI3MDAzNGRmODU1ZCJdfSwicnciOnsibnMiOlsiMDE5ZGJmZmEtMmMwMS03ZTcyLTg2NGYtMjcwMDM0ZGY4NTVkIl19fSwicmlkIjoiMzJjMTYyNzctNjVhYS00YzMzLTg2ZmQtNDVmYTVmZTRmMDE5In0.DHxvKlqH_j9WnO3GBsHNDKhDKrDeVUEKu5exjGbUNkfV0RW5O7PztOLkKnwdKPcoinwnJmdHkU266lnfcKRBAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

