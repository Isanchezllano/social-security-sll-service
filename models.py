from sqlalchemy import Column, Integer, String, Date
from database import Base


class Worker(Base):
    __tablename__ = "worker"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    cc = Column(Integer, nullable=False, unique=True)
    address = Column(String(255), nullable=False)
    phone = Column(String(255), nullable=False)

    eps_name = Column(String(255), nullable=False)
    eps_affiliation_date = Column(Date, nullable=True)
    eps_end_date = Column(Date, nullable=True)

    pension_name = Column(String(255), nullable=False)

    ccf_name = Column(String(255), nullable=False, default="COMFENALCO")
    ccf_affiliation_date = Column(Date, nullable=True)
    ccf_end_date = Column(Date, nullable=True)

    arl_name = Column(String(255), nullable=False, default="POSITIVA")
    arl_affiliation_date = Column(Date, nullable=True)
    arl_end_date = Column(Date, nullable=True)
