from fastapi import FastAPI
from google.adk.runners import Runner
from app.agents.root_agent import root_agent
from app.db.db import Base, engine

app = FastAPI()
Base.metadata.create_all(bind=engine)

runner = Runner(agent=root_agent)

@app.post("/query")
def query(q: str):
    response = runner.run(input=q)
    return {"response": response}