# MCP Study Tools

A local Model Context Protocol (MCP) server that exposes simple learning tools for an AI study assistant. The project demonstrates MCP tool creation, resource exposure, client-server communication, input validation, structured error handling, and basic agent-style tool selection.

## Features

- **Topic Explanation:** Provides a simple explanation of a requested topic.
- **Study Plan Generator:** Creates a study plan with a duration limited to 1–14 days.
- **Revision Checklist:** Generates a checklist to support effective revision.
- **Read-Only Resource:** Exposes a course outline through `project://course-outline`.
- **Input Validation:** Rejects empty topics, excessively long topics, and invalid study durations.
- **Structured Errors:** Returns consistent error objects instead of crashing on invalid input.
- **MCP Client Testing:** Connects to the server, lists tools, calls tools, and reads resources.
- **Agent-Style Demonstration:** Selects an appropriate tool, checks an allowlist, and executes the tool through the MCP client.

## Technologies Used

- Python
- Model Context Protocol (MCP) Python SDK
- Asyncio
- Standard Input/Output (stdio) transport

## Project Structure

```text
mcp-study-tools/
│
├── server.py
├── client_test.py
├── agent_demo.py
├── requirements.txt
├── .env.example
├── .gitignore
│
└── docs/
    └── mcp-checkpoint-report.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd mcp-study-tools
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

The requirements file uses the MCP Python SDK v1 API:

```text
mcp[cli]>=1.28,<2
```

Python 3.11 or newer is recommended.

## Running the Tests

### Test the MCP server with the client

```bash
python client_test.py
```

The client:
1. Connects to the local MCP server.
2. Lists the available tools.
3. Calls `explain_topic`.
4. Calls `create_study_plan`.
5. Tests empty-topic validation.
6. Reads the course-outline resource.

### Run the agent demonstration

```bash
python agent_demo.py
```

The demonstration receives a user request, selects the appropriate tool, checks whether the tool is allowed, and calls it through the MCP client.

### Inspect the MCP server

```bash
mcp dev server.py
```

This opens the MCP Inspector for interactive testing of the server's tools and resources.

## Available Tools

| Tool | Description |
|---|---|
| `explain_topic` | Provides a short explanation of a learning topic. |
| `create_study_plan` | Generates a study plan for 1–14 days. |
| `generate_revision_checklist` | Creates a topic-based revision checklist. |

## Available Resource

| Resource URI | Description |
|---|---|
| `project://course-outline` | Provides the read-only course outline. |

## Error Handling and Validation

The server validates tool inputs before processing them.

Examples include:
- Empty topics return an `EMPTY_TOPIC` error.
- Topics exceeding 100 characters are rejected.
- Study-plan durations are restricted to 1–14 days.
- Invalid duration types return an `INVALID_DAYS` error.

Example structured error:

```json
{
  "success": false,
  "error": {
    "code": "EMPTY_TOPIC",
    "message": "Please provide a topic to explain."
  }
}
```

## Security Considerations

- Uses local stdio transport.
- Validates inputs before processing.
- Restricts the agent to an explicit tool allowlist.
- Does not execute arbitrary operating-system commands.
- Does not require API keys or expose sensitive credentials.
- Remote deployment would require HTTPS/TLS and authentication.

## Learning Outcomes

Through this project, I practised:

- Building a local MCP server with FastMCP.
- Defining and exposing MCP tools.
- Creating read-only MCP resources.
- Connecting an MCP client to a server.
- Validating tool arguments.
- Returning structured error responses.
- Implementing basic agent-style tool selection.
- Applying security principles to MCP applications.

## Documentation

Additional implementation details, architecture, test results, failure handling, and security notes are available in:

`docs/mcp-checkpoint-report.md`

## Conclusion

This project demonstrates the fundamentals of building and testing a local MCP server that exposes safe, structured learning tools for a study assistant.
