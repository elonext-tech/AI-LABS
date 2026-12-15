"""Opt-in integration checks. Requires a local Docker image and the MCP SDK."""
import asyncio
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from orchestration.isolate import verify


def failed(result):
    # MCP SDK 2.x renamed isError to is_error.
    return getattr(result, 'is_error', getattr(result, 'isError', None))


async def main(docker=True):
    if docker:
        if not verify('sum', '{"total":42}') or verify('sum', '{"total":41}'):
            raise RuntimeError('Isolated grading failed')
        if not verify('json', '[]') or verify('json', 'invalid'):
            raise RuntimeError('Isolated JSON check failed')
    params = StdioServerParameters(command=sys.executable, args=['-m', 'orchestration.mcp_server'])
    async with stdio_client(params) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            names = sorted(t.name for t in (await session.list_tools()).tools)
            if names != ['find_skills', 'list_departments', 'plan_task', 'route_task', 'skill_info', 'skill_procedure']:
                raise RuntimeError('Unexpected MCP tools')
            info = await session.call_tool('skill_info', {'name': 'pdf-ocr'})
            if failed(info) or 'pdf-ocr' not in info.content[0].text:
                raise RuntimeError('Unexpected metadata')
            body = await session.call_tool('skill_procedure', {'name': 'pdf-ocr'})
            if failed(body) or 'name: pdf-ocr' not in body.content[0].text:
                raise RuntimeError('Unexpected procedure')
            for bad in ('../catalog', 'Guard', 'unknown-skill'):
                if not failed(await session.call_tool('skill_procedure', {'name': bad})):
                    raise RuntimeError('Invalid name accepted')
            result = await session.call_tool('find_skills', {'query':'planilha','limit':1})
            if failed(result) or result.content[0].text != 'spreadsheet-report':
                raise RuntimeError('Unexpected search result')
            routed = await session.call_tool('route_task', {'query': 'pipeline de RAG com citações'})
            if failed(routed) or '"ai"' not in routed.content[0].text.replace("'", '"'):
                raise RuntimeError('Unexpected routing result')
            scoped = await session.call_tool('find_skills', {'query': 'RAG', 'limit': 2, 'department': 'ai'})
            # SDK 2.x returns one content item per list element.
            if failed(scoped) or 'rag-engineering' not in ' '.join(c.text for c in scoped.content):
                raise RuntimeError('Unexpected department search')
            planned = await session.call_tool('plan_task', {'query': 'o que é RAG e como funciona'})
            if failed(planned) or '"level": 1' not in planned.content[0].text.replace("'", '"'):
                raise RuntimeError('Unexpected plan')
            invalid = await session.call_tool('find_skills', {'query':'x','limit':0})
            if not failed(invalid):
                raise RuntimeError('Invalid request accepted')
    print(('Docker checks and ' if docker else '') + 'MCP stdio OK')


if __name__ == '__main__':
    asyncio.run(main(docker='--mcp-only' not in sys.argv[1:]))
