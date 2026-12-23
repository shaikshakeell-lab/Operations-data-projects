-- table name: candidates
SELECT stage, COUNT(*) AS total FROM candidates GROUP BY stage ORDER BY total DESC;
SELECT source, COUNT(*) AS total FROM candidates GROUP BY source ORDER BY total DESC;
SELECT COUNT(*) AS hr_assistant_candidates FROM candidates WHERE role = 'HR Assistant';
