from google.adk.agents import LlmAgent
from app.tools.mcp_tools import ALL_TOOLS

notes_agent = LlmAgent(
    name="notes_agent",
    model="gemini-1.5-flash",
    instruction="Manage notes",
    tools=ALL_TOOLS
)