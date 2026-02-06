from sqlalchemy import Column, Integer, Date, Boolean
from app.database import Base

class BillingPeriod(Base):
    __tablename__ = "billing_periods"

    id = Column(Integer, primary_key=True, index=True)

    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)

    packages_created = Column(Integer, default=0)
    amount_due = Column(Integer, default=0)  # 1 EGP per package

    paid = Column(Boolean, default=False)
