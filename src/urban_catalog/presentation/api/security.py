from environs import env
from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader
from starlette import status

API_KEY = env.str("X_API_KEY", "my_static_api_key")
API_KEY_NAME = "X-API-Key"

api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

async def get_api_key(api_key: str = Security(api_key_header)):
    """Проверка API ключа через Security"""
    if api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API Key",
        )
    return api_key