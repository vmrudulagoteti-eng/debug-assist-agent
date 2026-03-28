from fastapi import APIRouter, UploadFile, File
from agent.controller import AgentController
from agent.mcp_client import MCPClient
from agent.llm_client import gpt_planner

router = APIRouter(prefix="/agent", tags=["agent"])

agent = AgentController(
    llm_client=gpt_planner,
    mcp_client=MCPClient("http://localhost:8000"),
)

@router.post("/analyze")
async def analyze_log(file: UploadFile = File(...)):
    content = (await file.read()).decode("utf-8", errors="ignore")
    result = agent.run(content)
    return result