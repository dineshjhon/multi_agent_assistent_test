from google.adk.agents import LlmAgent
from app.agents.task_agent import task_agent
from app.agents.calendar_agent import calendar_agent
from app.agents.notes_agent import notes_agent

root_agent = LlmAgent(
    name="root_agent",
    model="gemini-1.5-flash",
    instruction="""
    You are an intelligent routing agent.

    Based on user query, decide which agent should handle:
    
    - task_agent → task management
    - calendar_agent → scheduling/events
    - notes_agent → notes
    
    If complex request, coordinate multiple agents.
    """,
    sub_agents=[task_agent, calendar_agent, notes_agent]
)