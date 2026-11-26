# kaggle-mcp

Agent skill and zero-dependency Python helper for **Kaggle's official remote MCP server** (`https://www.kaggle.com/mcp`, docs: [kaggle.com/docs/mcp](https://www.kaggle.com/docs/mcp)).

Includes:
- Official configuration snippets for **Gemini CLI**, **Claude Desktop**, **VS Code**, **Windsurf**, and **Antigravity** (both **OAuth 2.0** and **`KGAT_` Token Auth**).
- Complete reference for all **56 documented tools across 6 categories** (*Notebooks, Benchmarks, Competitions, Datasets, Models, Hackathons*) plus **20 extra tools** exposed live by `https://www.kaggle.com/mcp` (76 tools total).
- A zero-dependency Python helper (`scripts/kaggle_mcp_call.py`) for direct HTTP JSON-RPC + SSE calls when native MCP tools are unavailable in an active session.

## Authentication (OAuth 2.0 or `KGAT_` Token)

1. **OAuth 2.0:** Run `/mcp auth kaggle` in Gemini CLI, or call the `authorize` tool in OAuth-compliant clients.
2. **Token Authentication:** Generate a Kaggle Access Token at `https://www.kaggle.com/settings` → **Generate New Token** (must start with **`KGAT_`**).
   - *Do not use the legacy 32-character hex key from `~/.kaggle/kaggle.json`* — Kaggle's MCP server rejects it as `"Unauthenticated"`.

## Client Configuration Summary

- **Gemini CLI (`~/.gemini/settings.json`):** `gemini mcp add --transport http kaggle https://www.kaggle.com/mcp` (OAuth) or `"httpUrl": "https://www.kaggle.com/mcp"` with `"Authorization": "Bearer YOUR_KGAT_TOKEN"`.
- **Claude Desktop:** `npx mcp-remote https://www.kaggle.com/mcp` (+ `--header "Authorization: Bearer YOUR_KGAT_TOKEN"` for token auth).
- **VS Code (`settings.json`):** `"servers": { "kaggle": { "url": "https://www.kaggle.com/mcp", "type": "http" } }` (+ `"headers": { "authorization": "Bearer YOUR_KGAT_TOKEN" }` for token auth).
- **Windsurf (`~/.codeium/mcp_config.json`):** `"serverUrl": "https://www.kaggle.com/mcp"` (OAuth) or `npx -y mcp-remote` with `--header` (token auth).
- **Antigravity:** Native MCP servers live in `~/.gemini/config/mcp_config.json`. When `kaggle` is configured in `~/.gemini/settings.json` or `KAGGLE_API_TOKEN`, use `scripts/kaggle_mcp_call.py` directly.

See [SKILL.md](./SKILL.md) for full copy-paste JSON configs and [references/tools.md](./references/tools.md) for all 76 tools.

## Installation & Quick Usage

Clone or copy into your skills folder (`~/.agents/skills/kaggle-mcp` or `~/.gemini/config/skills/kaggle-mcp`):

```powershell
# Verify auth and weekly GPU/TPU quota
python scripts/kaggle_mcp_call.py --check

# List available tools (optional substring filter)
python scripts/kaggle_mcp_call.py --list --filter notebook

# Inspect a tool's live JSON input schema
python scripts/kaggle_mcp_call.py --schema save_notebook

# Call any tool (most Kaggle MCP tools wrap inputs in {"request": {...}})
python scripts/kaggle_mcp_call.py --tool search_notebooks --args '{"request": {"user": "<your-kaggle-username>"}}'
```
