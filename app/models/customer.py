from sqlalchemy import Column, Integer, String, DateTime, func
from sqlalchemy.orm import relationship
from app.database import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    recipients = relationship(
        "Recipient",
        back_populates="customer"
    )

    transfers = relationship(
        "Transfer",
        back_populates="customer",
        overlaps="recipient,transfers"
    )