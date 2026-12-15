
from typing import Any


def user_document(
    email: str,
    password_hash: str,
    name: str | None = None,
    city: str = "Astana",
    role: str = "analyst",
    full_name: str | None = None,
) -> dict[str, Any]:
    resolved_name = name or full_name or "NBS-Pulse User"
    return {
        "email": email.lower(),
        "passwordHash": password_hash,
        "name": resolved_name,
        "fullName": resolved_name,
        "role": role,
        "organization": "Astana IT University",
        "city": city,
    }
