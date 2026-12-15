
from abc import ABC, abstractmethod
from typing import Any


class IUserRepository(ABC):
    @abstractmethod
    async def find_by_email(self, email: str) -> dict[str, Any] | None:
        raise NotImplementedError

    @abstractmethod
    async def find_by_id(self, user_id: str) -> dict[str, Any] | None:
        raise NotImplementedError

    @abstractmethod
    async def insert(self, document: dict[str, Any]) -> str:
        raise NotImplementedError


class IAssetRepository(ABC):
    @abstractmethod
    async def list_all(self) -> list[dict[str, Any]]:
        raise NotImplementedError

    @abstractmethod
    async def find_by_id(self, asset_id: str) -> dict[str, Any] | None:
        raise NotImplementedError

    @abstractmethod
    async def find_by_slug(self, slug: str) -> dict[str, Any] | None:
        raise NotImplementedError

    @abstractmethod
    async def insert_many(self, documents: list[dict[str, Any]]) -> int:
        raise NotImplementedError

    @abstractmethod
    async def count(self) -> int:
        raise NotImplementedError

    @abstractmethod
    async def upsert_by_slug(self, slug: str, document: dict[str, Any]) -> None:
        raise NotImplementedError


class IAnalyticsRepository(ABC):
    @abstractmethod
    async def find_by_asset_id(self, asset_id: str) -> dict[str, Any] | None:
        raise NotImplementedError

    @abstractmethod
    async def insert_many(self, documents: list[dict[str, Any]]) -> int:
        raise NotImplementedError

    @abstractmethod
    async def count(self) -> int:
        raise NotImplementedError


class ICacheRepository(ABC):
    @abstractmethod
    async def get_json(self, key: str) -> Any | None:
        raise NotImplementedError

    @abstractmethod
    async def set_json(self, key: str, value: Any, ttl_seconds: int) -> None:
        raise NotImplementedError

    @abstractmethod
    async def delete(self, key: str) -> None:
        raise NotImplementedError

    @abstractmethod
    async def set(self, key: str, value: str, ttl_seconds: int) -> None:
        raise NotImplementedError

    @abstractmethod
    async def get(self, key: str) -> str | None:
        raise NotImplementedError


class IJwtService(ABC):
    @abstractmethod
    async def issue(self, user_id: str, email: str) -> str:
        raise NotImplementedError

    @abstractmethod
    async def decode(self, token: str) -> dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    async def revoke(self, token: str) -> None:
        raise NotImplementedError


class IAuthService(ABC):
    @abstractmethod
    async def register(self, name: str, email: str, password: str, city: str) -> dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    async def login(self, email: str, password: str) -> dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    async def me(self, user_id: str) -> dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    async def logout(self, token: str) -> None:
        raise NotImplementedError


class IAssetService(ABC):
    @abstractmethod
    async def list_assets(self) -> list[dict[str, Any]]:
        raise NotImplementedError

    @abstractmethod
    async def get_asset(self, asset_id: str) -> dict[str, Any]:
        raise NotImplementedError


class IAnalyticsService(ABC):
    @abstractmethod
    async def get_asset_analytics(self, asset_id: str, scenario: str) -> dict[str, Any]:
        raise NotImplementedError


class IAlertService(ABC):
    @abstractmethod
    async def evaluate(self, threshold: float, scenario: str) -> list[dict[str, Any]]:
        raise NotImplementedError
