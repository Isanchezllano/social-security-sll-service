import crud

def get_active_workers_all(db, year: int, month: int):
    workers_eps = crud.get_active_workers_eps(db, year, month)
    workers_arl = crud.get_active_workers_arl(db, year, month)
    workers_ccf = crud.get_active_workers_ccf(db, year, month)

    return {
        "EPS": workers_eps,
        "ARL": workers_arl,
        "CCF": workers_ccf,
    }