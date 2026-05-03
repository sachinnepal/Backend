import fastapi
import uvicorn

from fastapi import FastAPI
app = FastAPI()


#path parameters


  #example

database = {
      "sachin":{
          "name":"Sachin Nepal",
          "bio": "i am not happy"

      }
      
  }
@app.get("/{username}")
def userprofile(username):
  if username in database:
    return database[username]
  else :
    return "profile not found "
  

  