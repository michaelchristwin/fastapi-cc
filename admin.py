"""
Necessary admin definitions.
"""

import os
from sqladmin.authentication import AuthenticationBackend
from starlette.requests import Request
import bcrypt

from models import Session, User


class AdminAuth(AuthenticationBackend):
    """
    Admin Auth definition.
    """

    async def login(self, request: Request) -> bool:
        form = await request.form()
        username, password = form["username"], form["password"]

        session = Session()  # Create a new session for this request
        try:
            user = session.query(User).filter_by(username=username).first()

            # Check if the user exists, the password is correct, and they are an admin
            if not user or not user.is_admin:
                return False

            if bcrypt.checkpw(password.encode(), user.password.encode()):
                request.session.update({"user_id": user.id})
                return True
        finally:
            session.close()  # Always close the session

        return False

    async def logout(self, request: Request) -> bool:
        # Usually you'd want to just clear the session
        request.session.clear()
        return True

    async def authenticate(self, request: Request) -> bool:
        user_id = request.session.get("user_id")
        return user_id is not None


authentication_backend = AdminAuth(secret_key=os.getenv("SECRET_KEY"))
