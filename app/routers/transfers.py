
from typing import Literal


from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.customer import Customer
from app.models.recipient import Recipient
from app.models.transfer import Transfer
from app.schemas.transfer import TransferCreate, TransferResponse
from app.services.fee_service import calculate_fee

router = APIRouter(tags=["Transfers"])

# 1. CREATE A TRANSFER
@router.post(
    "/transfers",
    response_model=TransferResponse,
    status_code=status.HTTP_201_CREATED
)
def create_transfer(
    transfer_data: TransferCreate,
    db: Session = Depends(get_db)
):
    # Check whether the customer exists
    customer = db.query(Customer).filter(
        Customer.customer_id == transfer_data.customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    # Verify that the recipient belongs to this customer
    recipient = db.query(Recipient).filter(
        Recipient.recipient_id == transfer_data.recipient_id,
        Recipient.customer_id == transfer_data.customer_id
    ).first()

    if not recipient:
        raise HTTPException(
            status_code=404,
            detail="Recipient not found or does not belong to this customer"
        )

    # Calculate the transfer fee
    fee = calculate_fee(transfer_data.amount)
    total = transfer_data.amount + fee

    # Create the transfer record
    new_transfer = Transfer(
        customer_id=transfer_data.customer_id,
        recipient_id=transfer_data.recipient_id,
        amount=transfer_data.amount,
        fee=fee,
        total=total,
        status="PENDING"
    )

    try:
        db.add(new_transfer)
        db.commit()
        db.refresh(new_transfer)

        return new_transfer

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to create transfer"
        )


# 2. GET A TRANSFER BY ID
@router.get("/transfers/{transfer_id}", response_model=TransferResponse)
def get_transfer(
    transfer_id: int,
    db: Session = Depends(get_db)
):
    transfer = db.query(Transfer).filter(
        Transfer.transfer_id == transfer_id
    ).first()

    if not transfer:
        raise HTTPException(
            status_code=404,
            detail="Transfer not found"
        )

    return transfer


# 3. CANCEL A PENDING TRANSFER
@router.patch("/transfers/{transfer_id}/cancel", response_model=TransferResponse)
def cancel_transfer(
    transfer_id: int,
    db: Session = Depends(get_db)
):
    transfer = db.query(Transfer).filter(
        Transfer.transfer_id == transfer_id
    ).first()

    if not transfer:
        raise HTTPException(
            status_code=404,
            detail="Transfer not found"
        )

    if transfer.status != "PENDING":
        raise HTTPException(
            status_code=409,
            detail="Only pending transfers can be cancelled"
        )

    transfer.status = "CANCELLED"

    db.commit()
    db.refresh(transfer)

    return transfer


# 4. GET ALL TRANSFERS FOR A CUSTOMER
@router.get(
    "/customers/{customer_id}/transfers",
    response_model=list[TransferResponse]
)
def get_customer_transfers(
    customer_id: int,
    status_filter: Literal["PENDING", "PAID", "FAILED", "CANCELLED"] | None = Query(
        default=None,
        alias="status"
    ),
    db: Session = Depends(get_db)
):
    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    query = db.query(Transfer).filter(
        Transfer.customer_id == customer_id
    )

    if status_filter:
        query = query.filter(Transfer.status == status_filter)

    return query.order_by(Transfer.created_at.desc()).all()
