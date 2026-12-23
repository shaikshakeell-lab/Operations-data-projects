-- My SQL practice. Table name: candidates
-- How many candidates in total?
SELECT COUNT(*) FROM candidates;

-- Count candidates by stage
SELECT stage, COUNT(*) FROM candidates GROUP BY stage;

-- Count candidates by source
SELECT source, COUNT(*) FROM candidates GROUP BY source;

-- How many candidates are in interview?
SELECT COUNT(*) FROM candidates WHERE stage = 'Interview';
