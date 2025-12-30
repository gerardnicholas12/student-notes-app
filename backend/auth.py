import uuid
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()
sessions = {}

def create_token(user_id: int):
    token = str(uuid.uuid4())
    sessions[token] = user_id
    return token

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    if token not in sessions:
        raise HTTPException(status_code=401, detail="Unauthorized")

    return sessions[token]
