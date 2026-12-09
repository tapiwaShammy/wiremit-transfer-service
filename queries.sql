
-- =====================================================
-- WIREMIT TRANSFER SERVICE: REQUIRED SQL QUERIES
-- =====================================================

-- QUERY 1:
-- Find pending transfers older than one hour,
-- including customer and recipient names.

SELECT
    t.transfer_id,
    c.full_name AS customer_name,
    r.full_name AS recipient_name,
    t.amount,
    t.fee,
    t.total,
    t.status,
    t.created_at
FROM transfers t
JOIN customers c
    ON t.customer_id = c.customer_id
JOIN recipients r
    ON t.recipient_id = r.recipient_id
   AND t.customer_id = r.customer_id
WHERE t.status = 'PENDING'
  AND t.created_at < CURRENT_TIMESTAMP - INTERVAL '1 hour'
ORDER BY t.created_at ASC;


-- QUERY 2:
-- Calculate monthly transfer totals and fees
-- per customer, highest total first.

SELECT
    c.customer_id,
    c.full_name AS customer_name,
    DATE_TRUNC('month', t.created_at) AS transfer_month,
    SUM(t.amount) AS monthly_transfer_total,
    SUM(t.fee) AS monthly_fees,
    COUNT(t.transfer_id) AS number_of_transfers
FROM customers c
JOIN transfers t
    ON c.customer_id = t.customer_id
GROUP BY
    c.customer_id,
    c.full_name,
    DATE_TRUNC('month', t.created_at)
ORDER BY
    monthly_transfer_total DESC;


-- QUERY 3:
-- Find customers who have never made a transfer.

SELECT
    c.customer_id,
    c.full_name,
    c.email
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM transfers t
    WHERE t.customer_id = c.customer_id
)
ORDER BY c.customer_id;
