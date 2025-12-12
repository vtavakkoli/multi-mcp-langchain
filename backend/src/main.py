from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .agent_service import run_agent
from .config import CONFIG

app = FastAPI(title="LangChain MCP Backend")

# Allow frontend access (you can restrict origins later)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:6180"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat_endpoint(req: ChatRequest):
    try:
        print(f"📨 Processing: {req.message}")
        answer = await run_agent(req.message)
        return {"content": answer}
    except Exception as e:
        print(f"❌ Error: {e}")
        return {"content": f"System Error: {str(e)}"}

@app.get("/health")
def health():
    return {"status": "ok", "framework": "FastAPI + LangChain AgentExecutor"}
