"""Local stdio server with public metadata only. Requires the optional MCP SDK.

Tools are read-only and limited to first-party skills in catalog.json. No task
state, private memory, shell, provider controls or network access is exposed."""
import json
import re

from .policies import BASE, skills
from .departments import registry, route
from .orchestrator import plan
from .retrieval import rank
from .skillparts import select

FIELDS = ('name', 'description', 'area', 'platform', 'compatibility', 'version',
          'license', 'status', 'path')
NAME = re.compile(r'[a-z0-9][a-z0-9-]{0,63}')


def _own():
    entries = json.loads((BASE/'catalog.json').read_text(encoding='utf-8'))
    return {e['name']: e for e in entries
            if e['category'] == 'skills' and e['path'] == f"skills/{e['name']}/SKILL.md"}


def find_skills(query, limit=5, department=''):
    """Ranked first-party skill names for a task description (BM25), optionally
    limited to one department id (see list_departments)."""
    if (not isinstance(query, str) or type(limit) is not int or not 1 <= limit <= 50
            or not 1 <= len(query.strip()) <= 512 or not isinstance(department, str)):
        raise ValueError('Invalid query or limit')
    if department and department not in registry():
        raise ValueError('Unknown department')
    return rank(query, department=department or None)[:limit]


def list_departments():
    """The 20 departments with their skill names and agents by role (planner,
    executor, auditor). Names only: load a skill with skill_procedure."""
    return {key: dict(name=dep['pt'], en=dep['en'], skills=dep['skills'],
                      agents=dep['agents'], regulated=dep['regulated'])
            for key, dep in registry().items()}


def route_task(query):
    """Departments, up to three skills each and the agents a task needs.
    multi=True means the task needs collaboration between departments."""
    return route(query)


def plan_task(query):
    """Smallest team plan for a task: activation level 1 to 5, departments, agents,
    temporary profiles, up to three skills per department, ordered steps and the
    points that need human review. Names only; nothing is executed."""
    if not isinstance(query, str) or not 1 <= len(query.strip()) <= 512:
        raise ValueError('Invalid query')
    return plan(query)


def skill_info(name):
    """Public catalog metadata for one first-party skill."""
    if not isinstance(name, str) or not NAME.fullmatch(name):
        raise ValueError('Invalid skill name')
    entry = _own().get(name)
    if entry is None:
        raise ValueError('Unknown skill')
    return {key: entry[key] for key in FIELDS if key in entry}


def skill_procedure(name, sections='core'):
    """Hash-verified, screened SKILL.md text of one skill. By default only the
    core (activation, procedure, security, approval); ask for 'all' or a
    comma-separated list such as 'example,errors,references' when needed."""
    skill_info(name)
    if not isinstance(sections, str) or not re.fullmatch(r'core|all|[a-z]+(?:,[a-z]+){0,10}', sections):
        raise ValueError('Invalid sections')
    return select(skills([name])[name], sections)


def server():
    try:  # MCP Python SDK 2.x renamed FastMCP to MCPServer.
        from mcp.server.mcpserver import MCPServer as Server
    except ImportError:  # SDK 1.x
        from mcp.server.fastmcp import FastMCP as Server
    service = Server('EloNext Labs')
    for tool in (find_skills, skill_info, skill_procedure, list_departments, route_task, plan_task):
        service.tool()(tool)
    return service


if __name__ == '__main__':
    server().run(transport='stdio')
