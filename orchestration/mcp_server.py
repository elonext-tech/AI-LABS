"""Local stdio server with public metadata only. Requires the optional MCP SDK.

Tools are read-only and limited to first-party skills in catalog.json. No task
state, private memory, shell, provider controls or network access is exposed."""
import json
import re

from .policies import BASE, skills
from .retrieval import rank

FIELDS = ('name', 'description', 'area', 'platform', 'compatibility', 'version',
          'license', 'status', 'path')
NAME = re.compile(r'[a-z0-9][a-z0-9-]{0,63}')


def _own():
    entries = json.loads((BASE/'catalog.json').read_text(encoding='utf-8'))
    return {e['name']: e for e in entries
            if e['category'] == 'skills' and e['path'] == f"skills/{e['name']}/SKILL.md"}


def find_skills(query, limit=5):
    """Ranked first-party skill names for a task description (BM25)."""
    if (not isinstance(query, str) or type(limit) is not int or not 1 <= limit <= 74
            or not 1 <= len(query.strip()) <= 512):
        raise ValueError('Invalid query or limit')
    return rank(query)[:limit]


def skill_info(name):
    """Public catalog metadata for one first-party skill."""
    if not isinstance(name, str) or not NAME.fullmatch(name):
        raise ValueError('Invalid skill name')
    entry = _own().get(name)
    if entry is None:
        raise ValueError('Unknown skill')
    return {key: entry[key] for key in FIELDS if key in entry}


def skill_procedure(name):
    """Hash-verified, screened SKILL.md text of one skill, so an agent loads
    only the procedure it needs instead of the whole library."""
    skill_info(name)
    return skills([name])[name]


def server():
    try:  # MCP Python SDK 2.x renamed FastMCP to MCPServer.
        from mcp.server.mcpserver import MCPServer as Server
    except ImportError:  # SDK 1.x
        from mcp.server.fastmcp import FastMCP as Server
    service = Server('EloNext Labs')
    for tool in (find_skills, skill_info, skill_procedure):
        service.tool()(tool)
    return service


if __name__ == '__main__':
    server().run(transport='stdio')
