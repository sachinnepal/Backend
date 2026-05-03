import fastapi
import uvicorn

from fastapi import FastAPI
app = FastAPI()


#query parameters


  #example

database = {
      "sachin":{
          "name":"Sachin Nepal",
          "bio": "i am not happy"

      }
      
  }
@app.get("/")
def find_user(username:str,password:int):
    return f"The username is {username} and password is {password} "