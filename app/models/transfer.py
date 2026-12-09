
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Numeric,
    ForeignKey,
    ForeignKeyConstraint,
    CheckConstraint,
    func,
)
from sqlalchemy.orm import relationship

from app.database import Base


class Transfer(Base):
    __tablename__ = "transfers"

    transfer_id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id"),
        nullable=False
    )

    recipient_id = Column(Integer, nullable=False)

    amount = Column(Numeric(12, 2), nullable=False)
    fee = Column(Numeric(12, 2), nullable=False)
    total = Column(Numeric(12, 2), nullable=False)

    status = Column(String(20), nullable=False, default="PENDING")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    __table_args__ = (
        ForeignKeyConstraint(
            ["customer_id", "recipient_id"],
            ["recipients.customer_id", "recipients.recipient_id"]
        ),
        CheckConstraint("amount BETWEEN 10 AND 1000"),
        CheckConstraint("fee >= 2"),
        CheckConstraint("total = amount + fee"),
        CheckConstraint(
            "status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED')"
        ),
    )

    customer = relationship(
        "Customer",
        back_populates="transfers",
        overlaps="recipient,transfers"
    )

    recipient = relationship(
        "Recipient",
        back_populates="transfers",
        overlaps="customer,transfers"
    )
