-- ...existing code...
CREATE KEYSPACE IF NOT EXISTS evoting
WITH replication = {'class': 'SimpleStrategy', 'replication_factor': '1'};
-- ...existing code...

USE evoting;

CREATE TABLE voters (
    voter_id uuid PRIMARY KEY,
    name text,
    registered boolean
);

CREATE TABLE candidates (
    candidate_id uuid PRIMARY KEY,
    name text,
    party text
);

CREATE TABLE votes (
    vote_id uuid PRIMARY KEY,
    voter_id uuid,
    candidate_id uuid,
    timestamp timestamp
);
