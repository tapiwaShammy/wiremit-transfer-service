
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, UniqueConstraint, func
from sqlalchemy.orm import relationship

from app.database import Base


class Recipient(Base):
    __tablename__ = "recipients"

    recipient_id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.customer_id"), nullable=False)
    full_name = Column(String(100), nullable=False)
    phone_number = Column(String(20), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        UniqueConstraint("customer_id", "recipient_id"),
    )

    customer = relationship("Customer", back_populates="recipients")
    transfers = relationship(
    "Transfer",
    back_populates="recipient",
    overlaps="customer,transfers"
)
