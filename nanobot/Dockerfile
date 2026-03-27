# Multi-stage Dockerfile for nanobot gateway
# Uses uv for dependency management

# ---
# Stage 1: Build the application
# ---

ARG REGISTRY_PREFIX_DOCKER_HUB
FROM ${REGISTRY_PREFIX_DOCKER_HUB}astral/uv:python3.14-bookworm-slim AS builder
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy

# Omit development dependencies
ENV UV_NO_DEV=1

# Disable Python downloads
ENV UV_PYTHON_DOWNLOADS=0

WORKDIR /app

# Copy workspace-level files (pyproject.toml, uv.lock) from workspace context
COPY --from=workspace pyproject.toml uv.lock /app/

# Copy all workspace member projects needed for dependency resolution
COPY --from=workspace nanobot/pyproject.toml /app/nanobot/pyproject.toml
COPY --from=workspace mcp/pyproject.toml /app/mcp/pyproject.toml
COPY --from=workspace qwen-code-api/pyproject.toml /app/qwen-code-api/pyproject.toml
COPY --from=workspace nanobot-websocket-channel/pyproject.toml /app/nanobot-websocket-channel/pyproject.toml

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-install-workspace

# Copy nanobot, mcp, qwen-code-api, and nanobot-websocket-channel source from workspace context
COPY --from=workspace nanobot /app/nanobot
COPY --from=workspace mcp /app/mcp
COPY --from=workspace qwen-code-api /app/qwen-code-api
COPY --from=workspace nanobot-websocket-channel /app/nanobot-websocket-channel

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen

# ---
# Stage 2: Final runtime image
# ---

ARG REGISTRY_PREFIX_DOCKER_HUB
FROM ${REGISTRY_PREFIX_DOCKER_HUB}python:3.14.2-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV LANG=C.UTF-8

# Setup non-root user
RUN groupadd --system --gid 999 nonroot \
    && useradd --system --gid 999 --uid 999 --create-home nonroot

# Copy application from builder
COPY --from=builder --chown=nonroot:nonroot /app /app

# Place executables in the environment at the front of the path
ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONPATH="/app/nanobot"

USER nonroot

WORKDIR /app/nanobot

# Run the entrypoint which resolves config and starts gateway
CMD ["python", "/app/nanobot/entrypoint.py"]
