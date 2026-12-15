
from datetime import datetime, timedelta, timezone
from typing import Any
from uuid import uuid4

import jwt
from fastapi import HTTPException, status

from nbs_platform.config import JwtSettings
from nbs_platform.interfaces import ICacheRepository, IJwtService


class JwtService(IJwtService):
    def __init__(self, settings: JwtSettings, cache: ICacheRepository) -> None:
        self._settings = settings
        self._cache = cache

    async def issue(self, user_id: str, email: str) -> str:
        now = datetime.now(timezone.utc)
        jti = str(uuid4())
        payload = {
            "sub": user_id,
            "email": email,
            "jti": jti,
            "iat": int(now.timestamp()),
            "exp": int((now + timedelta(minutes=self._settings.expire_minutes)).timestamp()),
        }
        token = jwt.encode(payload, self._settings.secret, algorithm=self._settings.algorithm)
        ttl = self._settings.expire_minutes * 60
        await self._cache.set(f"session:{jti}", user_id, ttl)
        return token

    async def decode(self, token: str) -> dict[str, Any]:
        try:
            payload = jwt.decode(
                token,
                self._settings.secret,
                algorithms=[self._settings.algorithm],
            )
        except jwt.ExpiredSignatureError as exc:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expired") from exc
        except jwt.InvalidTokenError as exc:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token") from exc

        jti = payload.get("jti")
        if not jti or not await self._cache.get(f"session:{jti}"):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Session is not active")
        return payload

    async def revoke(self, token: str) -> None:
        try:
            payload = jwt.decode(
                token,
                self._settings.secret,
                algorithms=[self._settings.algorithm],
                options={"verify_exp": False},
            )
        except jwt.InvalidTokenError:
            return
        jti = payload.get("jti")
        if jti:
            await self._cache.delete(f"session:{jti}")
