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
            if [t.name for t in (await session.list_tools()).tools] != ['find_skills']:
                raise RuntimeError('Unexpected MCP tools')
            result = await session.call_tool('find_skills', {'query':'planilha','limit':1})
            if failed(result) or result.content[0].text != 'spreadsheet-report':
                raise RuntimeError('Unexpected search result')
            invalid = await session.call_tool('find_skills', {'query':'x','limit':0})
            if not failed(invalid):
                raise RuntimeError('Invalid request accepted')
    print(('Docker checks and ' if docker else '') + 'MCP stdio OK')


if __name__ == '__main__':
    asyncio.run(main(docker='--mcp-only' not in sys.argv[1:]))
