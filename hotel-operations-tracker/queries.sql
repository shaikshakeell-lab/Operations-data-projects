-- My SQL practice. Table name: hotel_requests
-- How many requests in total?
SELECT COUNT(*) FROM hotel_requests;

-- Count requests by status
SELECT status, COUNT(*) FROM hotel_requests GROUP BY status;

-- Count requests by department
SELECT department, COUNT(*) FROM hotel_requests GROUP BY department;

-- How many requests are still waiting?
SELECT COUNT(*) FROM hotel_requests WHERE status = 'Waiting';
