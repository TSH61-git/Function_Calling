from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent_service import agent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # מאפשר ל-React (ולכל אחד) לגשת
    allow_credentials=True,
    allow_methods=["*"],      # מאפשר POST, OPTIONS, GET וכו'
    allow_headers=["*"],      # מאפשר את כל ה-Headers
)

class UserMessage(BaseModel):
    message: str

@app.post("/chat")
async def chat_endpoint(user_input: UserMessage):
    response = agent(user_input.message)
    return {"reply": response}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)