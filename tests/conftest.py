
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from app.database import Base, get_db
from app.main import app
from app.models import Customer, Recipient, Transfer


@pytest.fixture
def client():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine,
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        db = TestingSessionLocal()

        customer = Customer(
            full_name="Test Customer",
            email="test@example.com",
        )
        db.add(customer)
        db.commit()
        db.refresh(customer)

        recipient = Recipient(
            customer_id=customer.customer_id,
            full_name="Test Recipient",
            phone_number="+263771234567",
        )
        db.add(recipient)
        db.commit()
        db.refresh(recipient)

        other_customer = Customer(
            full_name="Other Customer",
            email="other@example.com",
        )
        db.add(other_customer)
        db.commit()
        db.refresh(other_customer)

        yield {
            "client": test_client,
            "customer_id": customer.customer_id,
            "recipient_id": recipient.recipient_id,
            "other_customer_id": other_customer.customer_id,
        }

        db.close()

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()
