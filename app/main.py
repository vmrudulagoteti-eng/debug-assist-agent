from fastapi import FastAPI
from api.agent_routes import router as agent_router
from mcp.server import router as mcp_router

app = FastAPI(title="GenAI Log Analyzer (Agentic)")

app.include_router(agent_router)
app.include_router(mcp_router)