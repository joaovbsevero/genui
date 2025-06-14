# syntax=docker/dockerfile:1.4

# ---------------------------
# 1) Base OS + Python
# ---------------------------
FROM debian:trixie-slim AS base

WORKDIR /app

ENV PATH="/app/.venv/bin:${PATH}"

RUN rm /bin/sh \
    && ln -s /bin/bash /bin/sh \
    && apt-get update \
    && apt-get -y upgrade

# copy uv executable
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
# copy only your dependency definitions
COPY pyproject.toml uv.lock .python-version ./
COPY genui genui
COPY resources resources
# install pinned, production-only deps
RUN uv sync --no-install-project --no-dev --frozen

# ---------------------------
# 2.1) Run tests in app (with debugpy)
# ---------------------------
FROM base AS test
RUN uv sync --group debug --group test --no-install-project --frozen
CMD ["python", "-m", "debugpy", "--listen", "0.0.0.0:5678", "--wait-for-client", "-m", "pytest"]

# ---------------------------
# 2.2) Run app with debugpy
# ---------------------------
FROM base AS dev
RUN uv sync --group debug --no-install-project --frozen
CMD ["python", "-m", "debugpy", "--listen", "0.0.0.0:5678", "--wait-for-client", "-m", "genui"]

# ---------------------------
# 2.3) Run app 
# ---------------------------
FROM base AS prod
CMD ["python", "-m", "genui"]