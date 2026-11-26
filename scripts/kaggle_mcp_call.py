"""
CLI helper for calling Kaggle's official remote MCP server (https://www.kaggle.com/mcp)
over HTTP JSON-RPC + SSE without relying on native Antigravity MCP injection.

Token resolution order:
1. KAGGLE_API_TOKEN environment variable (must start with 'KGAT_')
2. ~/.gemini/settings.json -> mcpServers.kaggle.headers.Authorization

Usage examples:
    python kaggle_mcp_call.py --check
    python kaggle_mcp_call.py --list --filter notebook
    python kaggle_mcp_call.py --schema save_notebook
    python kaggle_mcp_call.py --tool get_accelerator_quota --args '{"request": {}}'
    python kaggle_mcp_call.py --tool save_notebook --args-file payload.json
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

KAGGLE_MCP_URL = "https://www.kaggle.com/mcp"
USER_AGENT = "Antigravity-Kaggle-MCP/1.0"


def resolve_auth_header() -> str:
    """Resolve the Authorization header value without printing any secret."""
    env_token = os.environ.get("KAGGLE_API_TOKEN", "").strip()
    if env_token:
        if not env_token.startswith("KGAT_"):
            raise ValueError(
                "KAGGLE_API_TOKEN is set but does not start with 'KGAT_'."
            )
        return f"Bearer {env_token}"

    settings_path = Path.home() / ".gemini" / "settings.json"
    if not settings_path.exists():
        raise FileNotFoundError(
            "KAGGLE_API_TOKEN not set and ~/.gemini/settings.json not found."
        )

    cfg = json.loads(settings_path.read_text(encoding="utf-8"))
    auth = (
        cfg.get("mcpServers", {})
        .get("kaggle", {})
        .get("headers", {})
        .get("Authorization", "")
        .strip()
    )
    if not auth or "<" in auth:
        raise ValueError(
            "No valid Kaggle Bearer token found in KAGGLE_API_TOKEN or ~/.gemini/settings.json."
        )
    token = auth[7:].strip() if auth.startswith("Bearer ") else auth
    if not token.startswith("KGAT_"):
        raise ValueError(
            "Token in ~/.gemini/settings.json does not start with 'KGAT_' (legacy kaggle.json keys are rejected by MCP)."
        )
    return f"Bearer {token}"


def parse_mcp_response(raw_text: str) -> dict[str, Any]:
    """Parse either an SSE 'data: ...' stream or a plain JSON-RPC response."""
    data_lines = [
        line[5:].strip()
        for line in raw_text.splitlines()
        if line.startswith("data:")
    ]
    if data_lines:
        return json.loads(data_lines[-1])
    return json.loads(raw_text)


def mcp_request(method: str, params: dict[str, Any], req_id: int = 1) -> dict[str, Any]:
    """Send a JSON-RPC 2.0 POST request to Kaggle's MCP server."""
    headers = {
        "Accept": "application/json, text/event-stream",
        "Content-Type": "application/json",
        "Authorization": resolve_auth_header(),
        "User-Agent": USER_AGENT,
    }
    payload = {
        "jsonrpc": "2.0",
        "id": req_id,
        "method": method,
        "params": params,
    }
    req = urllib.request.Request(
        KAGGLE_MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            return parse_mcp_response(raw)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"HTTP {exc.code} from Kaggle MCP: {body[:300]}") from exc


def list_tools() -> list[dict[str, Any]]:
    """Fetch all tools exposed by Kaggle's MCP server."""
    resp = mcp_request("tools/list", {})
    return resp.get("result", {}).get("tools", [])


def call_tool(name: str, arguments: dict[str, Any]) -> int:
    """Invoke a Kaggle MCP tool and print its result cleanly."""
    resp = mcp_request("tools/call", {"name": name, "arguments": arguments})
    if "error" in resp:
        print(json.dumps(resp["error"], indent=2, ensure_ascii=False))
        return 1

    result = resp.get("result", {})
    for item in result.get("content", []):
        if isinstance(item, dict) and "text" in item:
            print(item["text"])
        else:
            print(json.dumps(item, indent=2, ensure_ascii=False))
    return 1 if result.get("isError") else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Call Kaggle's official remote MCP server over HTTP JSON-RPC."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--check",
        action="store_true",
        help="Verify authentication by calling get_accelerator_quota.",
    )
    group.add_argument(
        "--list",
        action="store_true",
        help="List available Kaggle MCP tool names.",
    )
    group.add_argument(
        "--schema",
        metavar="TOOL",
        help="Print the inputSchema of a specific Kaggle MCP tool.",
    )
    group.add_argument(
        "--tool",
        metavar="TOOL",
        help="Invoke a Kaggle MCP tool by name.",
    )
    parser.add_argument(
        "--filter",
        default="",
        help="Case-insensitive substring filter for --list.",
    )
    parser.add_argument(
        "--args",
        default="{}",
        help="JSON string of tool arguments (used with --tool).",
    )
    parser.add_argument(
        "--args-file",
        help="Path to a UTF-8 JSON file containing tool arguments (used with --tool).",
    )
    args = parser.parse_args()

    try:
        if args.check:
            return call_tool("get_accelerator_quota", {"request": {}})

        if args.list:
            needle = args.filter.lower()
            tools = [
                t for t in list_tools()
                if not needle or needle in t.get("name", "").lower()
            ]
            for tool in tools:
                desc = (tool.get("description") or "").splitlines()[0][:80]
                print(f"{tool.get('name')}: {desc}")
            return 0

        if args.schema:
            matches = [t for t in list_tools() if t.get("name") == args.schema]
            if not matches:
                print(f"Tool not found: {args.schema}", file=sys.stderr)
                return 1
            print(json.dumps(matches[0], indent=2, ensure_ascii=False))
            return 0

        if args.tool:
            if args.args_file:
                tool_args = json.loads(
                    Path(args.args_file).read_text(encoding="utf-8")
                )
            else:
                tool_args = json.loads(args.args)
            return call_tool(args.tool, tool_args)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
