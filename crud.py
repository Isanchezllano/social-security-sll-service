from fastapi import HTTPException
from sqlalchemy.orm import Session
import models
import schemas
from utils.dates import month_range
from sqlalchemy import or_


def get_workers(db: Session):
    return db.query(models.Worker).all()


def get_worker_by_cc(db: Session, cc: int):
    return db.query(models.Worker).filter(models.Worker.cc == cc).first()


def create_worker(db: Session, worker: schemas.WorkerCreate):
    db_worker = models.Worker(
        name=worker.name,
        cc=worker.cc,
        address=worker.address,
        phone=worker.phone,
        eps_name=worker.eps_name,
        eps_affiliation_date=worker.eps_affiliation_date,
        eps_end_date=worker.eps_end_date,
        pension_name=worker.pension_name,
        ccf_name=worker.ccf_name,
        ccf_affiliation_date=worker.ccf_affiliation_date,
        ccf_end_date=worker.ccf_end_date,
        arl_name=worker.arl_name,
        arl_affiliation_date=worker.arl_affiliation_date,
        arl_end_date=worker.arl_end_date
    )

    if db_worker.cc > 999999999999999:
        raise HTTPException(status_code=400, detail="CC must be less than 15 characters")

    if get_worker_by_cc(db, db_worker.cc) is not None:
        raise HTTPException(status_code=400, detail="CC already exists")

    db.add(db_worker)
    db.commit()
    db.refresh(db_worker)
    return db_worker


def get_active_workers_by_affiliation(db: Session, affiliation_col, end_col, year: int, month: int):
    start, end = month_range(year, month)

    return (
        db.query(models.Worker)
        .filter(
            affiliation_col < end,
            or_(
                end_col.is_(None),
                end_col >= start
            )
        )
        .all()
    )


def get_active_workers_eps(db: Session, year: int, month: int):
    return get_active_workers_by_affiliation(
        db,
        models.Worker.eps_affiliation_date,
        models.Worker.eps_end_date,
        year,
        month
    )


def get_active_workers_arl(db: Session, year: int, month: int):
    return get_active_workers_by_affiliation(
        db,
        models.Worker.arl_affiliation_date,
        models.Worker.arl_end_date,
        year,
        month
    )


def get_active_workers_ccf(db: Session, year: int, month: int):
    return get_active_workers_by_affiliation(
        db,
        models.Worker.ccf_affiliation_date,
        models.Worker.ccf_end_date,
        year,
        month
    )
