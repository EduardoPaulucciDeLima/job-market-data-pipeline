CREATE TABLE IF NOT EXISTS jobs (
    job_id INTEGER PRIMARY KEY,
    title TEXT,
    company TEXT,
    location TEXT,
    job_type TEXT,
    publication_date DATE,
    is_remote BOOLEAN,
    main_technology TEXT
);

CREATE INDEX IF NOT EXISTS idx_technology ON jobs(main_technology);
CREATE INDEX IF NOT EXISTS idx_remote ON jobs(is_remote);
