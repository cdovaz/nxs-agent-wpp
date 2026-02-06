# app/agent/graph.py
from langgraph.graph import StateGraph, END
from app.agent.state import AgentState
from app.agent.nodes.chatbot import call_model
from app.agent.tools.definitions import tools_node # Nó pronto do LangGraph
from app.agent.edges.routing import route_tools

# 1. Inicializa o grafo
workflow = StateGraph(AgentState)

# 2. Adiciona os Nós
workflow.add_node("agent", call_model)
workflow.add_node("tools", tools_node)

# 3. Define as Arestas (Fluxo)
workflow.set_entry_point("agent")

# Aresta Condicional: Do agente, vai pra onde?
workflow.add_conditional_edges(
    "agent",
    route_tools,
    {"tools": "tools", "__end__": END}
)

# Aresta Normal: Depois da ferramenta, volta pro agente pensar
workflow.add_edge("tools", "agent")

# 4. Compila
app = workflow.compile()