from agent import run_agent

# Test 1: Feed a fake bid email, should extract and save to DB
fake_email = """
From: procurement@neom.com
Subject: RFP - Smart City Sensors

We are seeking proposals for the supply and installation of 
smart city sensor networks across NEOM Phase 1. 
Budget: $2,000,000. Deadline for submission: July 15, 2026.
Please respond to this email with your proposal.
"""

print("=== Test 1: Save opportunity ===")
#run_agent(f"Process this bid email and save the opportunity to the database:\n{fake_email}")

print("\n=== Test 2: Query the DB ===")
#run_agent("Show me all opportunities in the database with their client and value.")
print("\n=== Test 3: Create presentation ===")
run_agent(f"Process this bid email, save it to the database, and create a presentation:\n{fake_email}")