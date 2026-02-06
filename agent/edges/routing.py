# app/agent/edges/routing.py
from app.agent.state import AgentState
from google.genai import types


def route_tools(state: AgentState):
    last_message = state["messages"][-1]
    # Se a IA retornou tool_calls, vá para o nó de ferramentas
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    # Senão, encerre o ciclo (responda ao usuário)
    return "__end__"