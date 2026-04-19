from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Multi-Agent AI System Running"}
from agents.task_agent import handle_task

@app.post("/execute")
def execute(query: str):
    return handle_task(query)
from agents.coordinator import handle_request

@app.post("/execute")
def execute(query: str):
    return handle_request(query)