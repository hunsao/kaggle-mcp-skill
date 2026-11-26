---
name: kaggle-mcp
description: >-
  Connects to and invokes tools on Kaggle's official remote MCP server
  (https://www.kaggle.com/mcp) using OAuth 2.0 or a KGAT_ Bearer token from
  KAGGLE_API_TOKEN or ~/.gemini/settings.json. Covers client setup (Gemini CLI,
  Claude Desktop, VS Code, Windsurf, Antigravity), all 6 tool categories, and a
  zero-dependency HTTP JSON-RPC helper when native MCP tools are unavailable.
---

# Kaggle MCP Connection Guide

Official remote MCP server URL: **`https://www.kaggle.com/mcp`** (docs: `https://www.kaggle.com/docs/mcp`).

## Authentication Options

### Option 1: OAuth 2.0 (Interactive)
- **Gemini CLI:** run `/mcp auth kaggle` after adding the server.
- **Other OAuth-capable clients/IDEs:** call the `authorize` MCP tool.

### Option 2: Token Authentication (`KGAT_` Bearer Token)
For clients without OAuth 2.0 support or headless scripts:
1. Go to `https://www.kaggle.com/settings` → **API → Generate New Token** (or **Create New Token**) → **Copy**.
2. Confirm the token begins with **`KGAT_`** (or `KGAT`).

> [!IMPORTANT]
> **Never use the legacy 32-character hex key from `~/.kaggle/kaggle.json`.**
> `https://www.kaggle.com/mcp` requires a `KGAT_` Bearer token. Legacy keys fail tool calls with `"Unauthenticated"` even if `authorize` responds `"User is already authorized."`. Never print or log any token.

---

## Official Client Configurations

### Gemini CLI (`~/.gemini/settings.json`)
```bash
# OAuth 2.0 setup
gemini mcp add --transport http kaggle https://www.kaggle.com/mcp
# then run inside Gemini CLI: /mcp auth kaggle
```
Or token auth in `~/.gemini/settings.json`:
```json
{
  "mcpServers": {
    "kaggle": {
      "transport": "http",
      "httpUrl": "https://www.kaggle.com/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_KGAT_TOKEN"
      }
    }
  }
}
```

### Claude Desktop (via `mcp-remote`)
```json
{
  "mcpServers": {
    "kaggle": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://www.kaggle.com/mcp",
        "--header",
        "Authorization: Bearer YOUR_KGAT_TOKEN"
      ]
    }
  }
}
```
*(Omit `--header` and `"Authorization: Bearer YOUR_KGAT_TOKEN"` if using OAuth 2.0.)*

### VS Code (`settings.json`)
```json
{
  "servers": {
    "kaggle": {
      "url": "https://www.kaggle.com/mcp",
      "type": "http",
      "headers": {
        "authorization": "Bearer YOUR_KGAT_TOKEN"
      }
    }
  }
}
```
*(Omit `"headers"` if using OAuth 2.0.)*

### Windsurf (`~/.codeium/mcp_config.json`)
OAuth 2.0:
```json
{
  "mcpServers": {
    "kaggle": {
      "serverUrl": "https://www.kaggle.com/mcp"
    }
  }
}
```
Token auth:
```json
{
  "mcpServers": {
    "kaggle": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://www.kaggle.com/mcp",
        "--header",
        "Authorization: Bearer YOUR_KGAT_TOKEN"
      ]
    }
  }
}
```

### Antigravity (`~/.gemini/config/mcp_config.json` vs Direct HTTP Fallback)
- Antigravity reads native MCP configs from `~/.gemini/config/mcp_config.json` (not `~/.gemini/settings.json`).
- If `kaggle` MCP tools are not exposed in the active session (e.g., `server kaggle is not allowed in this context`), use [kaggle_mcp_call.py](./scripts/kaggle_mcp_call.py) directly over HTTPS.

---

## Direct HTTP Helper (`scripts/kaggle_mcp_call.py`)

`scripts/kaggle_mcp_call.py` uses Python's standard library (`urllib.request`) over HTTP JSON-RPC + SSE and resolves your `KGAT_` token in this order:
1. `KAGGLE_API_TOKEN` environment variable (note: GUI/IDE sessions started before setting a Windows user env var won't inherit it until restarted).
2. Fallback: `~/.gemini/settings.json` → `mcpServers.kaggle.headers.Authorization`.

### Commands

```powershell
# 1. Verify authentication and check weekly GPU/TPU quota
python C:\Users\<User>\.agents\skills\kaggle-mcp\scripts\kaggle_mcp_call.py --check

# 2. List available tools (76 tools live; optional filter)
python C:\Users\<User>\.agents\skills\kaggle-mcp\scripts\kaggle_mcp_call.py --list --filter notebook

# 3. Inspect a tool's exact JSON inputSchema
python C:\Users\<User>\.agents\skills\kaggle-mcp\scripts\kaggle_mcp_call.py --schema save_notebook

# 4. Call any tool (note the {"request": {...}} wrapper)
python C:\Users\<User>\.agents\skills\kaggle-mcp\scripts\kaggle_mcp_call.py --tool search_notebooks --args '{"request": {"user": "<your-kaggle-username>"}}'

# 5. Call with a JSON payload file (recommended for save_notebook)
python C:\Users\<User>\.agents\skills\kaggle-mcp\scripts\kaggle_mcp_call.py --tool save_notebook --args-file payload.json
```

---

## Tool Categories

The official documentation defines **56 tools across 6 categories**, while the live server exposes **76 tools** (adding quota/profile, forums, write-ups, episodes, and benchmark arenas):

1. **Notebooks (10):** `save_notebook` (use `machine_shape`; `enable_gpu`/`enable_tpu` are deprecated), `create_notebook_session`, `get_notebook_session_status`, `list_notebook_session_output`, `download_notebook_output`, `download_notebook_output_zip`, `cancel_notebook_session`, `get_notebook_info`, `list_notebook_files`, `search_notebooks`
2. **Competitions (14):** search, metadata, data files, leaderboards, submissions (`create_code_competition_submission`, `submit_to_competition`, `start_competition_submission_upload`)
3. **Datasets (13):** `search_datasets`, `get_dataset_info`, `list_dataset_files`, `download_dataset`, `create_dataset`, `create_dataset_version`, `upload_dataset_file`, `update_dataset_metadata`
4. **Models (12):** `list_models`, `get_model`, `create_model`, `create_model_variation`, `create_model_variation_version`, `download_model_variation_version`, `update_model`
5. **Hackathons (5):** `get_hackathon_overview`, `list_hackathon_tracks`, `list_hackathon_write_ups`, `get_hackathon_write_up`, `download_hackathon_write_ups`
6. **Benchmarks (2 documented + arena tools live):** `create_benchmark_task_from_prompt`, `get_benchmark_leaderboard`
7. **Live Account/Other Extras:** `get_accelerator_quota`, `get_user_profile`, `authorize`, `search_content`, forums, episodes

See [references/tools.md](./references/tools.md) for the complete per-tool parameter reference.
