import os
from fastapi import FastAPI
from pydantic import BaseModel
from agent import run_ai_agent

app = FastAPI()

class Query(BaseModel):
    text: str

@app.post("/ask")
def ask_agent(query: Query):
    # This calls your updated agent logic
    result = run_ai_agent(query.text)
    return {"response": result}

if __name__ == "__main__":
    import uvicorn
    # Cloud Run dynamic port handling
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)