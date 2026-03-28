from typing import Dict, Any, List
import json
import logging

LOG = logging.getLogger("agent.controller")

class AgentController:
    def __init__(
        self,
        llm_client,
        mcp_client,
        max_steps: int = 6,
        confidence_threshold: float = 0.85
    ):
        self.llm = llm_client
        self.mcp = mcp_client
        self.max_steps = max_steps
        self.confidence_threshold = confidence_threshold

    def run(self, log_snippet: str) -> Dict[str, Any]:
        """
        Main agent loop.
        """
        state = {
            "log": log_snippet,
            "observations": [],
            "solution": None,
            "confidence": 0.0
        }

        for step in range(self.max_steps):
            LOG.info("Agent step %d", step + 1)

            plan = self._plan(state)

            if plan["action"] == "stop":
                return {
                    "solution": state["solution"],
                    "confidence": state["confidence"],
                    "steps": state["observations"]
                }

            result = self._execute(plan)
            state["observations"].append({
                "tool": plan["tool"],
                "result": result
            })

            self._update_state(state, plan, result)

        return {
            "solution": state["solution"],
            "confidence": state["confidence"],
            "steps": state["observations"],
            "warning": "Max agent steps reached"
        }

    # ---------------- Internal ----------------

    def _plan(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Ask the LLM what to do next.
        """
        prompt = f"""
You are an autonomous SRE agent.

Goal:
Find the most accurate fix for the given log.

Rules:
- Prefer existing verified solutions.
- Use tools if helpful.
- Stop when confidence is high.

Log:
{state['log']}

Observations so far:
{json.dumps(state['observations'], indent=2)}

Respond strictly in JSON:
{{
  "action": "tool" | "stop",
  "tool": "<tool_name_if_any>",
  "args": {{ }},
  "reason": "<why>"
}}
"""
        response = self.llm(prompt)
        return json.loads(response)

    def _execute(self, plan: Dict[str, Any]) -> Any:
        """
        Execute a tool via MCP.
        """
        if plan["action"] != "tool":
            return None

        return self.mcp.call_tool(
            tool=plan["tool"],
            args=plan.get("args", {})
        )

    def _update_state(self, state, plan, result):
        """
        Update internal agent state.
        """
        if plan["tool"] == "call_llm_assistant":
            state["solution"] = result.get("solution", result)
            state["confidence"] = result.get("confidence", 0.7)

        if state["confidence"] >= self.confidence_threshold:
            state["observations"].append({
                "note": "Confidence threshold reached"
            })