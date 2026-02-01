from passlib.context import CryptContext 

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

fake_user_db = {
    'john' : {
        'username' : 'john',
        'hashed_password' : pwd_context.hash('secret123'),
    }
}

def get_user_name(username: str):
    user = fake_user_db.get(username) 
    return user  


def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)