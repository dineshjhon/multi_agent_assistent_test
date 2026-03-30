from google.adk.agents import LlmAgent
from app.tools.mcp_tools import ALL_TOOLS

task_agent = LlmAgent(
    name="task_agent",
    model="gemini-1.5-flash",
    instruction="""
    You manage tasks.
    Use tools to create, list tasks.
    """,
    tools=ALL_TOOLS
)