from sqlalchemy.orm import Session
import models
import schemas


def get_workers(db: Session):
    return db.query(models.Worker).all()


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
    db.add(db_worker)
    db.commit()
    db.refresh(db_worker)
    return db_worker
