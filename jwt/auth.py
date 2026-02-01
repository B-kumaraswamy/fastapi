from authlib.jose import jwt, JoseError 
from fastapi import HTTPException 
from datetime import datetime, timedelta, timezone

SECRET_KEY = "secret" 
ALGORITHM = "HS256" 
ACCESS_TOKEN_EXPIRY_MINUTES = 30  # Token expiry time in minutes 

def create_access_token(data: dict):
    header = {'alg' : ALGORITHM}
    expire = datetime.now(timezone.utc) + timedelta(ACCESS_TOKEN_EXPIRY_MINUTES)    
    payload = data.copy()
    
    payload.update({
        'exp': expire
    })
    
    return jwt.encode(header, payload, SECRET_KEY).decode('utf-8') 


def decode_access_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY)
        payload.validate()
        username = payload.get('sub')
        if not username:
            raise HTTPException(status_code=401, detail="Invalid token")
        return username  
    except JoseError as e:
        raise HTTPException(status_code=401, detail="Invalid token") from e
    