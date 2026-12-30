import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


server_params = StdioServerParameters(
    command=sys.executable,
    args=["server.py"]
)


def display_result(result):
    structured = (
        getattr(result, "structuredContent", None)
        or getattr(result, "structured_content", None)
    )

    if structured is not None:
        print(structured)
    else:
        for item in result.content:
            if hasattr(item, "text"):
                print(item.text)


async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            # 1. List available tools
            tools = await session.list_tools()

            print("\nAVAILABLE TOOLS")

            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description}")

            # 2. Call explain_topic
            print("\nTEST 1: EXPLAIN TOPIC")

            result = await session.call_tool(
                "explain_topic",
                arguments={"topic": "Photosynthesis"}
            )

            display_result(result)

            # 3. Call create_study_plan
            print("\nTEST 2: CREATE STUDY PLAN")

            result = await session.call_tool(
                "create_study_plan",
                arguments={
                    "topic": "Cell Biology",
                    "days": 5
                }
            )

            display_result(result)

            # 4. Test empty topic validation
            print("\nTEST 3: EMPTY TOPIC ERROR")

            result = await session.call_tool(
                "explain_topic",
                arguments={"topic": ""}
            )

            display_result(result)

            # 5. Read the resource
            print("\nTEST 4: COURSE OUTLINE RESOURCE")

            resource = await session.read_resource(
                "project://course-outline"
            )

            for item in resource.contents:
                if hasattr(item, "text"):
                    print(item.text)


if __name__ == "__main__":
    asyncio.run(main())
