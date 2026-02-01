from fastapi import FastAPI, Depends, Form, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="token"
)  # tokenUrl → tells FastAPI where tokens are issued. Here "/token" is the endpoint for token generation.


@app.post("/token")
def login(username: str = Form(...), password: str = Form(...)):
    if username == "rahul" and password == "password123":
        return {"access_token": "valid_token", "token_type": "bearer"}
    raise HTTPException(status_code=400, detail="Invalid credentials")


def decode_token(token: str):
    if token == "valid_token":
        return {"name": "rahul"}
    raise HTTPException(status_code=401, detail="Invalid token")


def check_user_auth(token: str = Depends(oauth2_scheme)):
    return decode_token(token)


@app.get("/protected-route")
def protected_route(user: str = Depends(check_user_auth)):
    return {
        "message": f"Hello, {user['name']}! You have access to this protected route."
    }
