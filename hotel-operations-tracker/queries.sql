-- table name: hotel_requests
SELECT status, COUNT(*) AS total FROM hotel_requests GROUP BY status ORDER BY total DESC;
SELECT department, COUNT(*) AS total FROM hotel_requests GROUP BY department ORDER BY total DESC;
SELECT request_type, COUNT(*) AS total FROM hotel_requests GROUP BY request_type ORDER BY total DESC;
SELECT room_type, COUNT(*) AS total, SUM(nights) AS total_nights FROM hotel_requests GROUP BY room_type ORDER BY total DESC;
SELECT COUNT(*) AS high_priority_waiting FROM hotel_requests WHERE priority = 'High' AND status = 'Waiting';
SELECT AVG(nights) AS average_nights FROM hotel_requests;
