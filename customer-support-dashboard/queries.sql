-- table name: tickets
SELECT status, COUNT(*) AS total FROM tickets GROUP BY status ORDER BY total DESC;
SELECT category, COUNT(*) AS total FROM tickets GROUP BY category ORDER BY total DESC;
SELECT AVG(resolution_days) AS average_days FROM tickets;
SELECT COUNT(*) AS high_priority_open FROM tickets WHERE priority = 'High' AND status = 'Open';
