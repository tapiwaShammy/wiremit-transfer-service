# Wiremit Transfer Service

A RESTful money transfer API built with **Python, FastAPI, PostgreSQL and Docker**. The service supports customer transfers, recipient ownership validation, automatic transaction fee calculation, transfer cancellation and customer transfer history.

## Features

- Create money transfers.
- Validate customers and recipient ownership.
- Validate transfer amounts between $10 and $1,000.
- Automatically calculate transaction fees.
- Retrieve individual transfers.
- Cancel pending transfers.
- Retrieve customer transfer history.
- Filter transfers by status.
- PostgreSQL database with sample data.
- Automated tests using pytest.
- Docker Compose deployment.
- GitHub Actions continuous integration.

## Technology Stack

- Python 3.13
- FastAPI
- PostgreSQL 16
- SQLAlchemy
- Pydantic
- Docker and Docker Compose
- Pytest
- GitHub Actions

## Engineering Focus and Technical Approach

For this practical assessment, I chose to place my primary focus on **Backend Engineering**, supported by **Data Engineering and DevOps**.

### Backend Engineering

I prioritised building a clean, structured and well-validated REST API using FastAPI. My implementation focuses on transfer processing, customer and recipient validation, transaction fee calculation, transfer cancellation and customer transaction history. I also implemented automated tests to verify the main API operations and business rules.

### Data Engineering

I designed a relational PostgreSQL database consisting of customers, recipients and transfers. I focused on maintaining data integrity through foreign keys, constraints and appropriate relationships. I also implemented the required SQL queries for pending transfers, monthly transaction summaries and customers who have never made a transfer.

### DevOps and Infrastructure

I used Docker and Docker Compose to containerise the application and database, making the service easier to run consistently. I also configured GitHub Actions to automate the execution of the test suite when changes are pushed to the repository.

### Areas for Further Improvement

The current implementation provides an interactive API through FastAPI Swagger documentation rather than a dedicated customer-facing web or mobile interface. A future improvement would be to introduce a simple frontend for initiating transfers, viewing transaction fees and tracking transfer history. Integration with an actual payment provider would also be required to support real money movement.

My decision to focus primarily on backend engineering allowed me to demonstrate API design, validation, database integration, testing and deployment while establishing a foundation that can be extended into other engineering disciplines.

## Transaction Fee Calculation

The service calculates fees using:

`Fee = MAX(Amount × 3%, $2.00)`

Examples:

| Transfer Amount | Fee |
|---:|---:|
| $10.00 | $2.00 |
| $50.00 | $2.00 |
| $66.67 | $2.00 |
| $100.00 | $3.00 |
| $1,000.00 | $30.00 |

The total payable amount is calculated as:

`Total = Transfer Amount + Fee`

## Getting Started

### Prerequisites

- Docker Desktop
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/tapiwaShammy/wiremit-transfer-service.git
cd wiremit-transfer-service
```

Create your environment file:

```bash
cp .env.example .env
```

Update the database password in `.env` if required.

Build and start the application:

```bash
docker compose up --build -d
```

The PostgreSQL database is initialized using `schema.sql`, which includes the database schema and sample records.

### Access the API

API base URL:

`http://localhost:8000`

Interactive API documentation:

`http://localhost:8000/docs`

Health check:

`http://localhost:8000/health`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API and database health |
| POST | `/transfers` | Create a new transfer |
| GET | `/transfers/{transfer_id}` | Retrieve a transfer |
| PATCH | `/transfers/{transfer_id}/cancel` | Cancel a pending transfer |
| GET | `/customers/{customer_id}/transfers` | Retrieve customer transfer history |

Customer transfer history supports an optional status filter:

`GET /customers/1/transfers?status=CANCELLED`

### Example: Create a Transfer

Request:

```json
{
  "customer_id": 1,
  "recipient_id": 1,
  "amount": 100
}
```

A successful request returns HTTP `201 Created`, with the calculated fee, total and `PENDING` status.

## Database

The database contains three main tables:

- `customers` – Stores customer information.
- `recipients` – Stores recipients associated with customers.
- `transfers` – Stores transfer details, fees, totals and statuses.

The database includes sample data for three customers, four recipients and ten transfers.

## SQL Queries

The required SQL queries are provided in `queries.sql`:

1. Pending transfers older than one hour, including customer and recipient names.
2. Monthly transfer totals and fees per customer, ordered by highest total.
3. Customers who have never made a transfer.

## Running Tests

Build the API image:

```bash
docker compose build api
```

Run the automated tests:

```bash
docker compose run --rm --no-deps api python -m pytest tests/ -v
```

The test suite covers fee calculations and transfer API functionality.

## Continuous Integration

GitHub Actions is configured in `.github/workflows/ci.yml`.

Automated tests run on pushes and pull requests targeting the `main` branch.

## Project Structure

```text
wiremit-transfer-service/
│
├── app/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── config.py
│   ├── database.py
│   └── main.py
│
├── tests/
│   ├── conftest.py
│   ├── test_fee_service.py
│   └── test_transfers.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── schema.sql
├── queries.sql
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Author Shamayne Hore

Developed as a practical engineering assessment for the Wiremit Graduate Trainee Engineering programme.