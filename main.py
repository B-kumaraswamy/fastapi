from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI() 

class User(BaseModel):
    name: str
    age: int
    
    

'''
app.add_api_route("/user", home, methods=["GET"], response_model=User)
'''
@app.get("/user", response_model=User) 
def home():
    return User(name="John Doe", age=30)

