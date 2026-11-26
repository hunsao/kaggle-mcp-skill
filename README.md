# kaggle-mcp

Agent skill and zero-dependency Python helper to connect to and invoke tools on Kaggle's official remote MCP server (`https://www.kaggle.com/mcp`) over HTTP JSON-RPC + SSE.

Useful when native MCP tools are unavailable or unconfigured in your active agent session (e.g., when your token is set in `KAGGLE_API_TOKEN` or `~/.gemini/settings.json` rather than `~/.gemini/config/mcp_config.json`).

## Features

- **Zero external dependencies**: Uses Python standard library (`urllib.request`, `json`, `argparse`).
- **Secure token resolution**: Reads `KAGGLE_API_TOKEN` first, falling back to `~/.gemini/settings.json` (`mcpServers.kaggle.headers.Authorization`), without ever printing secrets.
- **Legacy key guard**: Explicitly rejects old 32-character hex keys from `~/.kaggle/kaggle.json` (which Kaggle MCP rejects as `"Unauthenticated"`), requiring a `KGAT_` token.
- **Full tool access**: Supports listing all 76 Kaggle MCP tools, inspecting JSON input schemas, and invoking tools with inline JSON or `--args-file`.

## Setup

1. Generate a modern Kaggle Access Token (`KGAT_...`) at `https://www.kaggle.com/settings` under **API → Create New Token**.
2. Provide the token via either:
   - Environment variable: `KAGGLE_API_TOKEN=KGAT_...`
   - Or `~/.gemini/settings.json`:
     ```json
     {
       "mcpServers": {
         "kaggle": {
           "transport": "http",
           "httpUrl": "https://www.kaggle.com/mcp",
           "headers": {
             "Authorization": "Bearer KGAT_..."
           }
         }
       }
     }
     ```
3. Place this folder at `~/.agents/skills/kaggle-mcp` or `~/.gemini/config/skills/kaggle-mcp`.

## Usage

```powershell
# Verify authentication and inspect weekly GPU/TPU quota
python scripts/kaggle_mcp_call.py --check

# List available tools (optional substring filter)
python scripts/kaggle_mcp_call.py --list --filter notebook

# Inspect a tool's input schema
python scripts/kaggle_mcp_call.py --schema save_notebook

# Call a tool
python scripts/kaggle_mcp_call.py --tool search_notebooks --args '{"request": {"user": "<your-kaggle-username>"}}'
```

See [SKILL.md](./SKILL.md) for full agent instructions.
