from google.adk.agents import LlmAgent
from app.tools.mcp_tools import ALL_TOOLS

calendar_agent = LlmAgent(
    name="calendar_agent",
    model="gemini-1.5-flash",
    instruction="Handle scheduling and events",
    tools=ALL_TOOLS
)