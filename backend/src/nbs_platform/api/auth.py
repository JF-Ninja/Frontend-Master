
from fastapi import APIRouter, Depends, Header

from nbs_platform.dependencies import auth_service_dep, current_user_dep, jwt_service_dep
from nbs_platform.interfaces import IAuthService, IJwtService
from nbs_platform.schema.auth import LoginRequest, LoginResponse, RegisterRequest, UserPublic
from nbs_platform.schema.common import StatusMessage

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=LoginResponse, status_code=201)
async def register(payload: RegisterRequest, service: IAuthService = Depends(auth_service_dep)):
    return await service.register(payload.name, payload.email, payload.password, payload.city)


@router.post("/login", response_model=LoginResponse)
async def login(payload: LoginRequest, service: IAuthService = Depends(auth_service_dep)):
    return await service.login(payload.email, payload.password)


@router.get("/me", response_model=UserPublic)
async def me(user: dict = Depends(current_user_dep)):
    return user


@router.post("/logout", response_model=StatusMessage)
async def logout(
    authorization: str | None = Header(default=None),
    jwt_service: IJwtService = Depends(jwt_service_dep),
    service: IAuthService = Depends(auth_service_dep),
):
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1]
        await jwt_service.decode(token)
        await service.logout(token)
    return {"detail": "Signed out"}
