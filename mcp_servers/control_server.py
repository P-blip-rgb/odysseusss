"""
Control MCP Server
Odysseus'u kontrol etmek için ilk MCP sunucusu.
"""

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

server = Server("control")


@server.list_tools()
async def list_tools():
    return [
        Tool(
            name="hello_control",
            description="Test control tool",
            inputSchema={
                "type": "object",
                "properties": {}
            },
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "hello_control":
        return [
            TextContent(
                type="text",
                text="Merhaba! Control MCP çalışıyor."
            )
        ]

    return [
        TextContent(
            type="text",
            text="Bilinmeyen komut."
        )
    ]


async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options(),
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())