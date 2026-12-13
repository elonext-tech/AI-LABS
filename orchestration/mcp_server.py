"""Local stdio server with public metadata only. Requires the optional MCP SDK."""
from .retrieval import rank


def server():
    try:  # MCP Python SDK 2.x renamed FastMCP to MCPServer.
        from mcp.server.mcpserver import MCPServer as Server
    except ImportError:  # SDK 1.x
        from mcp.server.fastmcp import FastMCP as Server
    service = Server('EloNext Labs')

    @service.tool()
    def find_skills(query: str, limit: int = 5) -> list[str]:
        """Look up first-party skill names without reading any private tasks."""
        if not 1 <= limit <= 74 or not 1 <= len(query.strip()) <= 512:
            raise ValueError('Invalid query or limit')
        return rank(query)[:limit]

    return service


if __name__ == '__main__':
    server().run(transport='stdio')
