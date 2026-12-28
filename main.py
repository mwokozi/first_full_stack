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

@app.post("/users", status_code=201)  # create a user
def create_user(name: str = Form()):  # read the "name" field
    users.append(name)  # save it
    return {"name": name}  # reply with JSON

@app.get("/users")  # list users
def list_users():  # list handler
    return users  # sent as JSON
