from cassandra.cluster import Cluster
import uuid
from datetime import datetime

# Connect to Cassandra cluster
cluster = Cluster(['127.0.0.1'])  # Use Cassandra cluster IP addresses
session = cluster.connect('evoting')

# Register a voter
def register_voter(name):
    voter_id = uuid.uuid4()
    session.execute(
        "INSERT INTO voters (voter_id, name, registered) VALUES (%s, %s, %s)",
        (voter_id, name, True)
    )
    print(f"Voter registered: {name} with ID {voter_id}")
    return voter_id

# Add candidate
def add_candidate(name, party):
    candidate_id = uuid.uuid4()
    session.execute(
        "INSERT INTO candidates (candidate_id, name, party) VALUES (%s, %s, %s)",
        (candidate_id, name, party)
    )
    print(f"Candidate added: {name} from {party} with ID {candidate_id}")
    return candidate_id

# Cast vote
def cast_vote(voter_id, candidate_id):
    # Check if voter exists and is registered
    voter = session.execute(
        "SELECT registered FROM voters WHERE voter_id=%s", (voter_id,)
    ).one()
    if not voter or not voter.registered:
        print("Voter not registered or invalid.")
        return False
    
    # Check if voter already voted
    existing_vote = session.execute(
        "SELECT * FROM votes WHERE voter_id=%s ALLOW FILTERING", (voter_id,)
    ).one()
    if existing_vote:
        print("Voter has already cast a vote.")
        return False
    
    vote_id = uuid.uuid4()
    session.execute(
        "INSERT INTO votes (vote_id, voter_id, candidate_id, timestamp) VALUES (%s, %s, %s, %s)",
        (vote_id, voter_id, candidate_id, datetime.now())
    )
    print("Vote cast successfully.")
    return True

# Tally votes
def tally_votes():
    rows = session.execute("SELECT candidate_id, COUNT(*) as vote_count FROM votes GROUP BY candidate_id ALLOW FILTERING")
    print("Vote Tally:")
    for row in rows:
        candidate = session.execute(
            "SELECT name FROM candidates WHERE candidate_id=%s", (row.candidate_id,)
        ).one()
        print(f"{candidate.name}: {row.vote_count} votes")

# Example usage
if __name__ == "__main__":
    # Add candidates
    c1 = add_candidate("Alice", "Party A")
    c2 = add_candidate("Bob", "Party B")

    # Register voters
    v1 = register_voter("John Doe")
    v2 = register_voter("Jane Smith")

    # Cast votes
    cast_vote(v1, c1)
    cast_vote(v2, c2)

    # Attempt duplicate vote
    cast_vote(v1, c2)  # Should reject

    # Tally votes
    tally_votes()
