# bes-mcp-oauth

Shared **Google OAuth proxy** for BES MCP servers running over HTTP transport.

Google does not support OAuth Dynamic Client Registration (DCR), so MCP clients
(Claude Code, the claude.ai connector) can't register with it directly. This
package makes *your* FastMCP server the authorization server clients register
with, and brokers a second OAuth exchange with Google behind the scenes. Clients
need only your server URL — never a Google client id/secret.

Extracted from `github-repo-rag` so every BES MCP server shares one
implementation. Consumers today: `github-repo-rag` (bes-codebases) and
`tupaia-metadata-mcp`.

## Install

```toml
# pyproject.toml
dependencies = [
    "bes-mcp-oauth @ git+https://github.com/beyondessential/bes-mcp-oauth@v0.1.0",
]
```

## Use

```python
from bes_mcp_oauth import GoogleOAuthProxyProvider  # + GoogleTokenVerifier
```

Wire it into `FastMCP(auth_server_provider=..., auth=AuthSettings(...))` and mount
the callback route — see `github-repo-rag/mcp_server.py` or
`tupaia-metadata-mcp/server.py` for the exact wiring, and the required env
(`MCP_PUBLIC_URL`, `GOOGLE_OAUTH_CLIENT_ID`, `GOOGLE_OAUTH_CLIENT_SECRET`,
`GOOGLE_ALLOWED_DOMAIN` / `GOOGLE_ALLOWED_EMAILS`).

## SDK compatibility

Targets the **mcp 1.x** FastMCP auth-provider API. `mcp` 2.x removed
`mcp.server.fastmcp`; the `<2` cap in `pyproject.toml` keeps every consumer on a
compatible SDK. Bump deliberately if/when the API is ported to 2.x.

## Layout

| File | Purpose |
|---|---|
| `bes_mcp_oauth/oauth_proxy.py` | `GoogleOAuthProxyProvider` — the DCR proxy / authorization server |
| `bes_mcp_oauth/auth.py` | `GoogleTokenVerifier` — validates Google tokens, enforces domain/email allowlist |
| `bes_mcp_oauth/__init__.py` | re-exports both |
