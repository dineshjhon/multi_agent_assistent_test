from google.adk.tools import Tool
from app.tools.task_functions import create_task, list_tasks, complete_task
from app.tools.calendar_functions import create_event, list_events
from app.tools.notes_functions import create_note, list_notes


# 🧠 Task Tools
create_task_tool = Tool(
    name="create_task",
    description="Create a new task with a title",
    func=create_task
)

list_tasks_tool = Tool(
    name="list_tasks",
    description="Get all tasks",
    func=list_tasks
)

complete_task_tool = Tool(
    name="complete_task",
    description="Mark a task as completed using task_id",
    func=complete_task
)


# 📅 Calendar Tools
create_event_tool = Tool(
    name="create_event",
    description="Schedule an event with title and ISO datetime",
    func=create_event
)

list_events_tool = Tool(
    name="list_events",
    description="List all events",
    func=list_events
)


# 📝 Notes Tools
create_note_tool = Tool(
    name="create_note",
    description="Save a note",
    func=create_note
)

list_notes_tool = Tool(
    name="list_notes",
    description="List all notes",
    func=list_notes
)


# 🔥 ALL TOOLS
ALL_TOOLS = [
    create_task_tool,
    list_tasks_tool,
    complete_task_tool,
    create_event_tool,
    list_events_tool,
    create_note_tool,
    list_notes_tool
]