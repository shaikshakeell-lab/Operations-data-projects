-- My SQL practice. Table name: leads
-- How many leads in total?
SELECT COUNT(*) FROM leads;

-- Count leads by stage
SELECT stage, COUNT(*) FROM leads GROUP BY stage;

-- Count leads by country
SELECT country, COUNT(*) FROM leads GROUP BY country;

-- How many leads are new?
SELECT COUNT(*) FROM leads WHERE stage = 'New';
