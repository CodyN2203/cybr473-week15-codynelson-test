## This Code Leaked from the company GitHub.
## It was commited as part of the codebase in a miscellaneous scripts folder.
## It appears it was used to create a few service accounts for the company.

import csv
import random
from examples.previous.cracking.password_hasher import hash_password

# Linda from the CyberSecurity Team emailed me these ten preapproved passwords to use for creating bot accounts.

passwords_for_bot_accounts = [
    "f7e3c5e6-4f7a-4f6e-9d4e-3a1c0e8b2f7c",
    "3b1e9a2c-9c4f-4a6e-b2b4-d62fbe7cc1a1",
    "9d847c2e-1f3b-4d6a-8c1a-72e0fcb314e9",
    "a4f1c0b9-2f3e-4a8d-a0e7-99b2e7cd4a63",
    "c18f2b34-8b7d-412f-b1c8-2f5a4e1d9d70",
    "e71c4f29-63d2-4c7e-b9b8-4d3f51c88920",
    "2f8c7e5b-d1a4-4177-93b0-0e3a4c8d52f4",
    "79b0d3ee-6f14-4f67-9c0a-3348dfb12af6",
    "54ce1d72-0f8e-4bb8-8d5a-79a1cec62c0e",
    "d2a87f3c-2e1f-4d79-b4e3-1fd90c583df3"
]

users = []
for i in range(1, 11):
    username = f"user{i}"
    password = random.choice(passwords_for_bot_accounts)
    hashed_pw = hash_password(password).decode("utf-8")
    users.append((username, hashed_pw))

# Write CSV file
with open("../assets/bot_accounts.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["username", "password_hash"])
    writer.writerows(users)

print("bot_accounts.csv generated successfully. It can now be commited to the database to create the accounts.")
