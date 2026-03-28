import requests

class MCPClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def call_tool(self, tool: str, args: dict):
        resp = requests.post(
            f"{self.base_url}/mcp/call",
            json={"tool": tool, "args": args},
            timeout=30
        )
        resp.raise_for_status()
        return resp.json()["result"]