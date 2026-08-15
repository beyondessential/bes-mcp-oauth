"""Shared Google OAuth *proxy* for BES MCP servers (HTTP transport).

Extracted from github-repo-rag so every BES MCP server (bes-codebases,
tupaia-metadata-mcp, …) uses one source of truth for OAuth. See README.
"""

from .auth import GoogleTokenVerifier
from .oauth_proxy import GoogleOAuthProxyProvider

__all__ = ["GoogleOAuthProxyProvider", "GoogleTokenVerifier"]
