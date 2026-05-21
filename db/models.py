"""
SQLAlchemy models for Louisville HD Truck Dashboard
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

Base = declarative_base()


class FuelPrice(Base):
    __tablename__ = "fuel_prices"

    id = Column(Integer, primary_key=True)
    date = Column(String, nullable=False)
    zip_code = Column(String, default="40217")
    radius = Column(Integer, default=50)
    current_price = Column(Float)
    source = Column(String)
    metro_level = Column(Integer, default=0)  # 0=False, 1=True
    yoy_change = Column(String)
    yoy_percent = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


class DashboardRun(Base):
    __tablename__ = "dashboard_runs"

    id = Column(Integer, primary_key=True)
    run_date = Column(String)
    status = Column(String)  # success, partial, error
    tiles_updated = Column(JSON)
    duration_seconds = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)


def init_db(db_path: str = "data/dashboard.db"):
    engine = create_engine(f"sqlite:///{db_path}", echo=False)
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)