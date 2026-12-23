-- table name: applications_summary
SELECT category, count FROM applications_summary WHERE dimension = 'country' ORDER BY count DESC;
SELECT category, count FROM applications_summary WHERE dimension = 'status' ORDER BY count DESC;
SELECT SUM(count) AS total_applications FROM applications_summary WHERE dimension = 'status';
