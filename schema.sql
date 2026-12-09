
-- ==========================================
-- WIREMIT TRANSFER SERVICE - DATABASE SCHEMA
-- ==========================================

-- 1. CUSTOMERS TABLE
CREATE TABLE IF NOT EXISTS customers (
    customer_id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 2. RECIPIENTS TABLE
CREATE TABLE IF NOT EXISTS recipients (
    recipient_id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    full_name VARCHAR(100) NOT NULL,
    phone_number VARCHAR(20) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    -- Supports the composite foreign key in transfers
    UNIQUE (customer_id, recipient_id)
);

-- 3. TRANSFERS TABLE
CREATE TABLE IF NOT EXISTS transfers (
    transfer_id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    recipient_id INTEGER NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,
    fee NUMERIC(12, 2) NOT NULL,
    total NUMERIC(12, 2) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    -- Ensure recipient belongs to the specified customer
    FOREIGN KEY (customer_id, recipient_id)
        REFERENCES recipients(customer_id, recipient_id),

    -- Validate transfer values
    CHECK (amount BETWEEN 10 AND 1000),
    CHECK (fee >= 2),
    CHECK (total = amount + fee),
    CHECK (status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED'))
);

-- 4. INDEXES
CREATE INDEX IF NOT EXISTS idx_transfers_customer
    ON transfers(customer_id);

CREATE INDEX IF NOT EXISTS idx_transfers_status_created
    ON transfers(status, created_at);

-- ==========================================
-- SAMPLE CUSTOMERS
-- ==========================================

INSERT INTO customers (customer_id, full_name, email)
VALUES
    (1, 'Tapiwa Hore', 'tapiwa@example.com'),
    (2, 'John Moyo', 'john@example.com'),
    (3, 'Mary Banda', 'mary@example.com')
ON CONFLICT (customer_id) DO NOTHING;

-- ==========================================
-- SAMPLE RECIPIENTS
-- ==========================================

INSERT INTO recipients (recipient_id, customer_id, full_name, phone_number)
VALUES
    (1, 1, 'Peter Ndlovu', '+263771111111'),
    (2, 1, 'Sarah Dube', '+263772222222'),
    (3, 2, 'James Moyo', '+263773333333'),
    (4, 3, 'Grace Banda', '+263774444444')
ON CONFLICT (recipient_id) DO NOTHING;

-- ==========================================
-- SAMPLE TRANSFERS
-- ==========================================

INSERT INTO transfers
    (transfer_id, customer_id, recipient_id, amount, fee, total, status, created_at)
VALUES
    (1, 1, 1, 100.00, 3.00, 103.00, 'PENDING', NOW() - INTERVAL '3 hours'),
    (2, 1, 2, 50.00, 2.00, 52.00, 'PENDING', NOW() - INTERVAL '2 hours'),
    (3, 1, 1, 66.67, 2.00, 68.67, 'PENDING', NOW() - INTERVAL '20 minutes'),
    (4, 1, 2, 1000.00, 30.00, 1030.00, 'PAID', NOW() - INTERVAL '5 days'),
    (5, 1, 1, 10.00, 2.00, 12.00, 'FAILED', NOW() - INTERVAL '8 days'),
    (6, 2, 3, 200.00, 6.00, 206.00, 'PAID', NOW() - INTERVAL '1 day'),
    (7, 2, 3, 250.00, 7.50, 257.50, 'PENDING', NOW() - INTERVAL '4 hours'),
    (8, 2, 3, 80.00, 2.40, 82.40, 'CANCELLED', NOW() - INTERVAL '6 days'),
    (9, 2, 3, 75.00, 2.25, 77.25, 'PAID', NOW() - INTERVAL '10 days'),
    (10, 2, 3, 120.00, 3.60, 123.60, 'FAILED', NOW() - INTERVAL '12 days')
ON CONFLICT (transfer_id) DO NOTHING;

-- Keep SERIAL sequences in sync with manually inserted IDs
SELECT setval(
    pg_get_serial_sequence('customers', 'customer_id'),
    COALESCE((SELECT MAX(customer_id) FROM customers), 1)
);

SELECT setval(
    pg_get_serial_sequence('recipients', 'recipient_id'),
    COALESCE((SELECT MAX(recipient_id) FROM recipients), 1)
);

SELECT setval(
    pg_get_serial_sequence('transfers', 'transfer_id'),
    COALESCE((SELECT MAX(transfer_id) FROM transfers), 1)
);
