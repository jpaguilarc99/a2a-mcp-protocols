from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from datetime import datetime

from tell_time_models import TaskPayload

app = FastAPI()

@app.get("/.well-known/agent-card")
async def agent_card():
    return {
        "name": "TellTimeAgent",
        "description": "An agent that tells the current time when asked.",
        "url": "http://localhost:5000",
        "version": "1.0",
        "capabilities": {
            "streaming": False,
            "pushNotifications": False
        }
    }

@app.post("/tasks/send")
async def handle_task(request: TaskPayload):
    try:
        task = await request
        task_id = task.get('id')
        user_message = task["message"]["parts"][0]["text"]
    except (KeyError, IndexError, TypeError):
        return JSONResponse(content={"error": "Invalid task format"}, status_code=400)

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    reply_text = f"The current time is: {current_time}"

    return {
        "id": task_id,
        "status": {"state": "completed"},
        "messages": [
            task["message"],
            {
                "role": "agent",
                "parts": [{"text": reply_text}]
            }
        ]
    }