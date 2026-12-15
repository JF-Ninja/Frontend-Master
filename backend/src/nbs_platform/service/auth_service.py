
from typing import Any

from fastapi import HTTPException, status

from nbs_platform.interfaces import IAuthService, IJwtService, IUserRepository
from nbs_platform.utils import hash_password, verify_password


class AuthService(IAuthService):
    def __init__(self, users: IUserRepository, jwt_service: IJwtService) -> None:
        self._users = users
        self._jwt = jwt_service

    async def register(self, name: str, email: str, password: str, city: str) -> dict[str, Any]:
        normalized_email = email.lower()
        if await self._users.find_by_email(normalized_email) is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="An account with this email already exists")

        user = {
            "email": normalized_email,
            "passwordHash": hash_password(password),
            "name": name.strip(),
            "fullName": name.strip(),
            "city": city.strip() or "Astana",
            "role": "analyst",
            "organization": "Astana IT University",
        }
        user_id = await self._users.insert(user)
        user["id"] = user_id
        token = await self._jwt.issue(user_id, user["email"])
        return {
            "accessToken": token,
            "tokenType": "bearer",
            "user": self._public(user),
        }

    async def login(self, email: str, password: str) -> dict[str, Any]:
        user = await self._users.find_by_email(email)
        if user is None or not verify_password(password, user["passwordHash"]):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
        token = await self._jwt.issue(user["id"], user["email"])
        return {
            "accessToken": token,
            "tokenType": "bearer",
            "user": self._public(user),
        }

    async def me(self, user_id: str) -> dict[str, Any]:
        user = await self._users.find_by_id(user_id)
        if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
        return self._public(user)

    async def logout(self, token: str) -> None:
        await self._jwt.revoke(token)

    @staticmethod
    def _public(user: dict[str, Any]) -> dict[str, Any]:
        return {
            "id": user["id"],
            "name": user.get("name") or user.get("fullName", ""),
            "email": user["email"],
            "city": user.get("city", "Astana"),
            "role": user.get("role", "analyst"),
        }
