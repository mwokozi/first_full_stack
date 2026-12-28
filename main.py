from fastapi import FastAPI, Form  # app and form reader
from fastapi.responses import FileResponse  # sends a file

app = FastAPI()  # create the app
users: list[str] = []  # in-memory store

@app.get("/")  # page request
def index():  # home handler
    return FileResponse("index.html")  # send the page

@app.get("/styles.css")  # matches the href
def styles():  # handler for the stylesheet
    return FileResponse("styles.css")  # sent as text/css


from itertools import count  # ID generator
from pydantic import BaseModel  # typed models

class User(BaseModel):  # matches the TS interface
    id: int  # number in TS
    name: str  # string in TS

users: dict[int, User] = {}  # keyed by ID
ids = count(1)  # 1, 2, 3...

@app.post("/users", status_code=201)  # create
def create_user(name: str = Form()) -> User:  # form field in
    user = User(id=next(ids), name=name)  # build the user
    users[user.id] = user  # store it
    return user  # JSON out

@app.get("/users")  # list
def list_users() -> list[User]:  # typed response
    return list(users.values())  # all users

@app.delete("/users/{user_id}", status_code=204)  # delete
def delete_user(user_id: int):  # ID from the URL
    users.pop(user_id, None)  # ignore missing IDs

@app.get("/app.js")  # requested by the script tag
def script():  # handler
    return FileResponse("app.js")  # compiled JavaScript
