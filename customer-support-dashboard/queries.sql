-- My SQL practice. Table name: tickets
-- How many tickets in total?
SELECT COUNT(*) FROM tickets;

-- Count tickets by status
SELECT status, COUNT(*) FROM tickets GROUP BY status;

-- Count tickets by category
SELECT category, COUNT(*) FROM tickets GROUP BY category;

-- How many tickets are still open?
SELECT COUNT(*) FROM tickets WHERE status = 'Open';
