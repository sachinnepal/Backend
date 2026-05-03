import fastapi
import uvicorn
from fastapi import FastAPI
app=FastAPI()


@app.get("/hello")

def hello_world():
    return "hello Sachin "



@app.get("/")

def home():
    return "Welcome to home"

@app.post("/create")
def create_item(name: str):
    return {"message": f"{name} created"}
