FROM python:3.13-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    UV_SYSTEM_PYTHON=1

COPY pyproject.toml ./
COPY src ./src

RUN uv pip install --system --no-cache .

EXPOSE 8000

# Compose overrides this with --reload for development.
CMD ["uvicorn", "nbs_platform.main:app", "--host", "0.0.0.0", "--port", "8000"]
