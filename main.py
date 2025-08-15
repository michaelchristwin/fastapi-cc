"""
This is the entry file for my FastAPI carboncopy project.
"""

from typing import Union
from fastapi import FastAPI
from sqladmin import ModelView
from sqladmin import Admin
from dotenv import load_dotenv

from models import User, engine
from admin import authentication_backend

load_dotenv()

app = FastAPI()
admin = Admin(app=app, authentication_backend=authentication_backend, engine=engine)


class UserAdmin(ModelView, model=User):
    """
    UserAdmin model.
    """

    column_list = ["id", "name"]


admin.add_view(UserAdmin)


@app.get("/")
def read_root():
    """
    This is the root get handler.
    """
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    """
    This is a handler for /items endpoint.
    """
    return {"item_id": item_id, "q": q}
