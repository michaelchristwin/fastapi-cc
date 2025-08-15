"""
Script to create a super User for Admin panel.
"""

import os
import bcrypt
from dotenv import load_dotenv

from models import Session, engine, Base, User

load_dotenv()
# Create all database tables (if they don't exist)
Base.metadata.create_all(bind=engine)

# Create a session
session = Session()

# Create a new admin user
username = os.getenv("USERNAME")
password = os.getenv("PASSWORD")

hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

admin_user = User(username=username, password=hashed_password, is_admin=True)

# Add the user to the session and commit
session.add(admin_user)
session.commit()

# Close the session
session.close()

print("Admin user created successfully!")
