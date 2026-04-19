from agents.task_agent import handle_task
from agents.calendar_agent import handle_calendar
from agents.notes_agent import handle_notes

def handle_request(query):
    if "task" in query:
        return handle_task(query)
    elif "schedule" in query:
        return handle_calendar(query)
    elif "note" in query:
        return handle_notes(query)
    else:
        return {"message": "Unknown request"}
    
def handle_request(query):
    response = {}

    if "schedule" in query:
        response["event"] = handle_calendar(query)

    if "note" in query:
        response["note"] = handle_notes(query)

    return response