from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models
import database
import crud
import schemas

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/workers", response_model=list[schemas.WorkerResponse])
def read_workers(db: Session = Depends(get_db)):
    return crud.get_workers(db)


@app.post("/workers", response_model=schemas.WorkerResponse)
def create_worker(worker: schemas.WorkerCreate, db: Session = Depends(get_db)):
    return crud.create_worker(db, worker)
