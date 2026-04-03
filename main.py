from fastapi import FastAPI, Depends, Form
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request, HTTPException
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
import models, database, crud, schemas
from schemas import WorkerResponse
from services import get_active_workers_to_export, export_workers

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

    if cc > 999999999999999:
        raise HTTPException(status_code=400, detail="CC must be less than 15 characters") #This should be validated in schemas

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
def list_all_workers(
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
    year: Optional[int] = None,
    month: Optional[int] = None,
    db: Session = Depends(get_db)
):
    workers_eps = None
    workers_arl = None
    workers_ccf = None

    if year and month:
        workers_eps = crud.get_active_workers_eps(db, year, month)
        workers_arl = crud.get_active_workers_arl(db, year, month)
        workers_ccf = crud.get_active_workers_ccf(db, year, month)

    return templates.TemplateResponse(
        "active_workers.html",
        {
            "request": request,
            "year": year,
            "month": month,
            "workers_eps": workers_eps,
            "workers_arl": workers_arl,
            "workers_ccf": workers_ccf,
        }
    )

@app.get("/workers/active/export")
def export_active_workers(
    year: int,
    month: int,
    db: Session = Depends(get_db)
):
    workers_data = get_active_workers_to_export.get_active_workers_all(db, year, month)

    if not any(workers_data.values()):
        raise HTTPException(
            status_code=404,
            detail="No active workers found for the selected period"
        )

    excel_file = export_workers.export_active_workers_to_excel(workers_data)

    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={
            "Content-Disposition": (
                f"attachment; filename=active_workers_{year}_{month}.xlsx"
            )
        },
    )

@app.put("/workers/update/", response_class=HTMLResponse, response_model=WorkerResponse)
def update_worker(
    request: Request,
    worker_cc: int,
    worker_date: schemas.WorkerUpdate,
    db: Session = Depends(get_db)
):
    worker = crud.get_worker_by_cc(db, worker_cc)
    if not worker:
        raise HTTPException(status_code=404, detail="Worker not found")

    update_fields = worker_date.model_dump(exclude_unset=True)

    if not update_fields:
        raise HTTPException(status_code=404, detail="Not fields provided to update")

    for field, value in update_fields.items():
        setattr(worker, field, value)

    db.commit()
    db.refresh(worker)

    return templates.TemplateResponse(
        "worker_created.html",
        {"request": request, "worker": worker}
    )

@app.get("/workers/edit", response_class=HTMLResponse)
def edit_worker_form(
    request: Request,
    worker_cc: Optional[int] = None,
    db: Session = Depends(get_db)
):
    worker = None

    if worker_cc:
        worker = crud.get_worker_by_cc(db, worker_cc)

        if not worker:
            raise HTTPException(status_code=404, detail="Worker not found")

    return templates.TemplateResponse(
        "worker_edit.html",
        {
            "request": request,
            "worker": worker
        }
    )

@app.get("/worker/cc", response_class=HTMLResponse)
def get_one_worker(
    request: Request,
    worker_cc: Optional[int] = None, db: Session = Depends(get_db)
):
    worker = None
    if worker_cc:
        worker = crud.get_worker_by_cc(db, worker_cc)
        if not worker:
            raise HTTPException(status_code=404, detail="Worker not found")

    return templates.TemplateResponse(
        "worker_get.html",
        {
            "request": request,
            "worker": worker
        }
    )