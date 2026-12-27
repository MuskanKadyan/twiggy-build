
import asyncio
import os
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def main():
    headers = {"Authorization": f"Bearer {os.environ['MCP_TOKEN']}"}

    async with streamablehttp_client(
        "http://127.0.0.1:8000/mcp",
        headers=headers
    ) as (read, write, session_id):

        async with ClientSession(read, write) as session:
            await session.initialize()

            result = await session.call_tool(
                "track_order",
                arguments={
                    "order_id": "bce78b12-d1d8-49ec-82d9-f2384841d5dc"
                }
            )

            print("ORDER TRACKING RESULT")
            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)

            print("Tool error:", result.isError)

asyncio.run(main())


