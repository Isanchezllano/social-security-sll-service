from fastapi import FastAPI, Depends, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request, HTTPException
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
import models, database, crud, schemas

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse)
def welcome(request: Request):
    return templates.TemplateResponse("welcome.html", {"request": request})

@app.get("/add-worker", response_class=HTMLResponse)
def add_worker_form(request: Request):
    return templates.TemplateResponse("add_worker.html", {"request": request})


@app.post("/workers", response_class=HTMLResponse)
def create_worker_form(request: Request,
        name: str = Form(...),
        cc: int = Form(...),
        address: str = Form(...),
        phone: str = Form(...),
        eps_name: str = Form(...),
        eps_affiliation_date: Optional[date] = Form(None),
        eps_end_date: Optional[date] = Form(None),
        pension_name: str = Form(...),
        ccf_name: str = Form("COMFENALCO"),
        ccf_affiliation_date: Optional[date] = Form(None),
        ccf_end_date: Optional[date] = Form(None),
        arl_name: str = Form("POSITIVA"),
        arl_affiliation_date: Optional[date] = Form(None),
        arl_end_date: Optional[date] = Form(None),
        db: Session = Depends(get_db)
):
    worker_in = schemas.WorkerCreate(
        name=name,
        cc=cc,
        address=address,
        phone=phone,
        eps_name=eps_name,
        eps_affiliation_date=eps_affiliation_date,
        eps_end_date=eps_end_date,
        pension_name=pension_name,
        ccf_name=ccf_name,
        ccf_affiliation_date=ccf_affiliation_date,
        ccf_end_date=ccf_end_date,
        arl_name=arl_name,
        arl_affiliation_date=arl_affiliation_date,
        arl_end_date=arl_end_date
    )
    worker = crud.create_worker(db, worker_in)

    return templates.TemplateResponse(
        "worker_created.html",
        {"request": request, "worker": worker}
    )

@app.get("/workers", response_class=HTMLResponse)
def read_workers_page(
    request: Request,
    db: Session = Depends(get_db)
):
    workers = crud.get_workers(db)
    return templates.TemplateResponse(
        "workers.html",
        {
            "request": request,
            "workers": workers
        }
    )

@app.get("/workers/active/", response_class=HTMLResponse)
def active_workers(
    request: Request,
    affiliation: Optional[str] = None,
    year: Optional[int] = None,
    month: Optional[int] = None,
    db: Session = Depends(get_db)
):
    workers = None

    if affiliation and year and month:
        if affiliation == "eps":
            workers = crud.get_active_workers_eps(db, year, month)
        elif affiliation == "arl":
            workers = crud.get_active_workers_arl(db, year, month)
        elif affiliation == "ccf":
            workers = crud.get_active_workers_ccf(db, year, month)
        else:
            raise HTTPException(status_code=400, detail="Invalid affiliation")

    return templates.TemplateResponse(
        "active_workers.html",
        {
            "request": request,
            "workers": workers,
            "affiliation": affiliation,
            "year": year,
            "month": month,
        }
    )
