---
name: kaggle-mcp
description: >-
  Connects to and invokes tools on Kaggle's official remote MCP server
  (https://www.kaggle.com/mcp) using a KGAT_ Bearer token from KAGGLE_API_TOKEN
  or ~/.gemini/settings.json. Use when working with Kaggle notebooks, sessions,
  GPU/TPU quotas, datasets, models, or competitions when native Kaggle MCP tools
  are unavailable or unconfigured in the active Antigravity session.
---

# Kaggle MCP Connection Guide

Use this skill to authenticate and invoke tools on Kaggle's official remote MCP endpoint (`https://www.kaggle.com/mcp`) over HTTP JSON-RPC + SSE.

## Authentication Sources

Resolve the token in this order without ever printing or logging its value:

1. **Environment variable `KAGGLE_API_TOKEN`**: must start with `KGAT_`.
   - Note: Desktop/IDE sessions launched before setting a Windows user env var will not inherit `KAGGLE_API_TOKEN` until restarted.
2. **Fallback `~/.gemini/settings.json`**: read `mcpServers.kaggle.headers.Authorization` (expects `Bearer KGAT_...`).

> [!IMPORTANT]
> **Do NOT use the legacy 32-character hex key from `~/.kaggle/kaggle.json`.**
> Kaggle's MCP server requires a modern Kaggle Access Token starting with `KGAT_` (generated at `https://www.kaggle.com/settings` under **API → Create New Token**). Using the old 32-char key causes tool calls to return `"Unauthenticated"` even if `authorize` reports `"User is already authorized."`.

## Native MCP vs Direct HTTP Fallback

- Antigravity reads native MCP server configs from `~/.gemini/config/mcp_config.json`, while Gemini CLI / user setups often place `kaggle` in `~/.gemini/settings.json`.
- If `kaggle` tools are not exposed natively in the active session (e.g., `server kaggle is not allowed in this context`), run [kaggle_mcp_call.py](./scripts/kaggle_mcp_call.py) directly over HTTPS.

## Usage (`scripts/kaggle_mcp_call.py`)

Run commands from any directory using the absolute or relative path to the script:

1. **Verify authentication and check weekly GPU/TPU quota**:
   ```powershell
   python C:\Users\<User>\.agents\skills\kaggle-mcp\scripts\kaggle_mcp_call.py --check
   ```

2. **List available MCP tools (76 tools, optional substring filter)**:
   ```powershell
   python C:\Users\<User>\.agents\skills\kaggle-mcp\scripts\kaggle_mcp_call.py --list --filter notebook
   ```

3. **Inspect a tool's input JSON schema before calling it**:
   ```powershell
   python C:\Users\<User>\.agents\skills\kaggle-mcp\scripts\kaggle_mcp_call.py --schema save_notebook
   ```

4. **Call any Kaggle MCP tool**:
   Most Kaggle MCP tools wrap arguments inside a `"request"` object:
   ```powershell
   python C:\Users\<User>\.agents\skills\kaggle-mcp\scripts\kaggle_mcp_call.py --tool search_notebooks --args '{"request": {"user": "<your-kaggle-username>"}}'
   ```
   For large payloads (such as uploading a notebook with `save_notebook`), pass a JSON file:
   ```powershell
   python C:\Users\<User>\.agents\skills\kaggle-mcp\scripts\kaggle_mcp_call.py --tool save_notebook --args-file payload.json
   ```

## Common Notebook Workflow Tools

- `get_accelerator_quota`: Check remaining weekly GPU/TPU quota (`{"request": {}}`).
- `save_notebook`: Push/update and optionally run a Kaggle notebook (`{"request": {...}}`).
- `create_notebook_session` / `get_notebook_session_status` / `cancel_notebook_session`: Manage execution sessions.
- `list_notebook_session_output` / `download_notebook_output`: Retrieve generated outputs.
