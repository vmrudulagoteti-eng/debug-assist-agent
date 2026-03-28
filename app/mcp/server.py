from fastapi import APIRouter
from mcp.tools import faiss_lookup, feedback_lookup, call_llm_assistant

router = APIRouter(prefix="/mcp")

TOOLS = {
    "faiss_lookup": faiss_lookup,
    "feedback_lookup": feedback_lookup,
    "call_llm_assistant": call_llm_assistant
}

@router.post("/call")
def call_tool(payload: dict):
    tool = payload["tool"]
    args = payload.get("args", {})
    return {"result": TOOLS[tool](**args)}