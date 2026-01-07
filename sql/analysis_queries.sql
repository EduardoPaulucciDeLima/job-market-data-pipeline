SELECT main_technology, COUNT(*) AS total_jobs
FROM jobs
GROUP BY main_technology
ORDER BY total_jobs DESC
LIMIT 10;

SELECT is_remote, COUNT(*) AS total
FROM jobs
GROUP BY is_remote;

SELECT company, COUNT(*) AS total
FROM jobs
GROUP BY company
ORDER BY total DESC
LIMIT 10;
