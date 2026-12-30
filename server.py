from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Study Learning Tools")


@mcp.tool()
def explain_topic(topic: str) -> dict:
    """Provide a short learning explanation for a topic."""

    topic = topic.strip()

    if not topic:
        return {
            "success": False,
            "error": {
                "code": "EMPTY_TOPIC",
                "message": "Please provide a topic to explain."
            }
        }

    if len(topic) > 100:
        return {
            "success": False,
            "error": {
                "code": "TOPIC_TOO_LONG",
                "message": "Topic must not exceed 100 characters."
            }
        }

    return {
        "success": True,
        "topic": topic,
        "explanation": (
            f"{topic} is the subject you requested to study. "
            "Start by understanding its definition, key concepts, "
            "and practical examples."
        ),
        "next_step": f"Write down three important facts about {topic}."
    }


@mcp.tool()
def create_study_plan(topic: str, days: int = 7) -> dict:
    """Create a simple study plan. The number of days is limited to 1–14."""

    topic = topic.strip()

    if not topic:
        return {
            "success": False,
            "error": {
                "code": "EMPTY_TOPIC",
                "message": "A topic is required to create a study plan."
            }
        }

    if len(topic) > 100:
        return {
            "success": False,
            "error": {
                "code": "TOPIC_TOO_LONG",
                "message": "Topic must not exceed 100 characters."
            }
        }

    if type(days) is not int:
        return {
            "success": False,
            "error": {
                "code": "INVALID_DAYS",
                "message": "Days must be a whole number."
            }
        }

    days = max(1, min(days, 14))

    plan = []

    for day in range(1, days + 1):
        plan.append({
            "day": day,
            "task": (
                f"Study an important section of {topic} "
                f"and write down your key findings."
            )
        })

    return {
        "success": True,
        "topic": topic,
        "duration_days": days,
        "study_plan": plan
    }


@mcp.tool()
def generate_revision_checklist(topic: str) -> dict:
    """Generate a revision checklist for a given topic."""

    topic = topic.strip()

    if not topic:
        return {
            "success": False,
            "error": {
                "code": "EMPTY_TOPIC",
                "message": "Please provide a topic for your checklist."
            }
        }

    if len(topic) > 100:
        return {
            "success": False,
            "error": {
                "code": "TOPIC_TOO_LONG",
                "message": "Topic must not exceed 100 characters."
            }
        }

    checklist = [
        f"I can define {topic}.",
        f"I understand the main concepts of {topic}.",
        f"I can explain important terms related to {topic}.",
        f"I can give practical examples of {topic}.",
        f"I can answer practice questions about {topic}."
    ]

    return {
        "success": True,
        "topic": topic,
        "checklist": checklist
    }


@mcp.resource("project://course-outline")
def get_course_outline() -> str:
    """Return the read-only course outline for this study-tools project."""

    return """
    MCP Study Tools Course Outline

    1. Introduction to Model Context Protocol
    2. Understanding MCP servers and clients
    3. Creating and calling MCP tools
    4. Exposing read-only resources
    5. Input validation and structured errors
    6. Testing MCP tools with a client
    7. MCP security best practices
    """


if __name__ == "__main__":
    mcp.run(transport="stdio")
