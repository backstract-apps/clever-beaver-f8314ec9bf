

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-997409fd440e43288350dc24b669a09e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMzMjY0OTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNlMjdlLWQ5MDEtNzc5Yy1hMmFlLTJhZjI5MjY3ZjdmNiJdfSwicnciOnsibnMiOlsiMDE5Y2UyN2UtZDkwMS03NzljLWEyYWUtMmFmMjkyNjdmN2Y2Il19fSwicmlkIjoiNGUwYmU1ZWUtYTFlMy00YTc2LWIyYTEtMTZlNmNlODRkNzFlIn0.uf85lmHoR2lw59fwU_iItns15o5S7KyjEzgxJIaOc5vzU4GYfLe4mc_cG3so24fN61SDYrgane7VP8sz8G5yDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

