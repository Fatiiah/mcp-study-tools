import asyncio
import re
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


ALLOWED_TOOLS = {
    "explain_topic",
    "create_study_plan",
    "generate_revision_checklist"
}


def choose_tool(user_request: str):
    request = user_request.lower()

    topic_match = re.search(
        r"\babout\s+(.+?)[.!?]*$",
        user_request,
        re.IGNORECASE
    )

    topic = topic_match.group(1).strip(" .?!") if topic_match else ""

    if "checklist" in request:
        return "generate_revision_checklist", {
            "topic": topic
        }

    if "study plan" in request or "plan" in request:
        days_match = re.search(r"\b(\d+)[ -]day", request)
        days = int(days_match.group(1)) if days_match else 7

        return "create_study_plan", {
            "topic": topic,
            "days": days
        }

    return "explain_topic", {
        "topic": topic
    }


async def main():
    user_request = "Create a 5-day study plan about Photosynthesis."

    tool_name, arguments = choose_tool(user_request)

    print("USER REQUEST:", user_request)
    print("SELECTED TOOL:", tool_name)
    print("ARGUMENTS:", arguments)

    # Check whether the selected tool is permitted
    if tool_name not in ALLOWED_TOOLS:
        print("Blocked: This tool is not allowed.")
        return

    print("Permission check passed.")

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["server.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            result = await session.call_tool(
                tool_name,
                arguments=arguments
            )

            structured = (
                getattr(result, "structuredContent", None)
                or getattr(result, "structured_content", None)
            )

            print("\nTOOL RESULT:")

            if structured is not None:
                print(structured)
            else:
                for item in result.content:
                    if hasattr(item, "text"):
                        print(item.text)


if __name__ == "__main__":
    asyncio.run(main())
