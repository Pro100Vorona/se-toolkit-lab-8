"""Entrypoint for nanobot gateway in Docker.

Resolves environment variables into config.json at runtime,
then execs nanobot gateway.
"""

import json
import os
import sys
from pathlib import Path


def main():
    config_path = Path("/app/nanobot/config.json")
    resolved_path = Path("/app/nanobot/config.resolved.json")
    workspace_path = Path("/app/nanobot/workspace")

    # Load base config
    with open(config_path) as f:
        config = json.load(f)

    # Resolve LLM provider config from env vars
    llm_api_key = os.environ.get("LLM_API_KEY", "")
    llm_api_base = os.environ.get("LLM_API_BASE_URL", "")
    llm_api_model = os.environ.get("LLM_API_MODEL", "")

    if llm_api_key:
        config["providers"]["custom"]["apiKey"] = llm_api_key
    if llm_api_base:
        config["providers"]["custom"]["apiBase"] = llm_api_base

    # Update agent model
    if llm_api_model:
        config["agents"]["defaults"]["model"] = llm_api_model

    # Configure gateway (create if not exists)
    gateway_host = os.environ.get("NANOBOT_GATEWAY_CONTAINER_ADDRESS", "0.0.0.0")
    gateway_port = os.environ.get("NANOBOT_GATEWAY_CONTAINER_PORT", "18790")
    if "gateway" not in config:
        config["gateway"] = {}
    config["gateway"]["host"] = gateway_host
    config["gateway"]["port"] = int(gateway_port)

    # Configure webchat channel
    webchat_host = os.environ.get("NANOBOT_WEBCHAT_CONTAINER_ADDRESS", "0.0.0.0")
    webchat_port = os.environ.get("NANOBOT_WEBCHAT_CONTAINER_PORT", "8765")
    access_key = os.environ.get("NANOBOT_ACCESS_KEY", "")

    config["channels"]["webchat"] = {
        "enabled": True,
        "host": webchat_host,
        "port": int(webchat_port),
        "allow_from": ["*"],
    }

    if access_key:
        config["channels"]["webchat"]["access_key"] = access_key

    # Configure MCP servers with resolved env vars
    lms_backend_url = os.environ.get("NANOBOT_LMS_BACKEND_URL", "")
    lms_api_key = os.environ.get("NANOBOT_LMS_API_KEY", "")

    if lms_backend_url and lms_api_key:
        config["tools"]["mcpServers"]["lms"] = {
            "command": "python",
            "args": ["-m", "mcp_lms"],
            "env": {
                "NANOBOT_LMS_BACKEND_URL": lms_backend_url,
                "NANOBOT_LMS_API_KEY": lms_api_key,
            },
        }

    # Write resolved config
    with open(resolved_path, "w") as f:
        json.dump(config, f, indent=2)

    print(f"Resolved config written to {resolved_path}")

    # Exec nanobot gateway
    os.execvp(
        "nanobot",
        [
            "nanobot",
            "gateway",
            "--config",
            str(resolved_path),
            "--workspace",
            str(workspace_path),
        ],
    )


if __name__ == "__main__":
    main()
