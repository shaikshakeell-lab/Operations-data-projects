-- table name: leads
SELECT stage, COUNT(*) AS leads, SUM(value_eur) AS pipeline_eur FROM leads GROUP BY stage;
SELECT country, COUNT(*) AS leads, SUM(value_eur) AS pipeline_eur FROM leads GROUP BY country ORDER BY pipeline_eur DESC;
SELECT COUNT(*) AS open_leads FROM leads WHERE stage NOT IN ('Won', 'Lost');
