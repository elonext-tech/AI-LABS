"""Opt-in integration checks. Requires a local Docker image and the MCP SDK."""
import asyncio
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from orchestration.isolate import verify


async def main():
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
            if result.isError or result.content[0].text != 'spreadsheet-report':
                raise RuntimeError('Unexpected search result')
            invalid = await session.call_tool('find_skills', {'query':'x','limit':0})
            if not invalid.isError:
                raise RuntimeError('Invalid request accepted')
    print('Docker checks and MCP stdio OK')


if __name__ == '__main__':
    asyncio.run(main())
