import os
from dotenv import load_dotenv

# 1. Carrega as variáveis do arquivo .env para o os.environ
load_dotenv() 

# 2. Agora você pode acessar como se fosse uma variável de ambiente do sistema
api_key = os.getenv("GOOGLE_API_KEY")

# Verificação opcional (boa prática para debugging)
if not api_key:
    raise ValueError("A variável GOOGLE_API_KEY não foi encontrada. Verifique seu .env")

print("Chave carregada com sucesso!")

from app.agent.state import AgentState
from langchain_google_genai import ChatGoogleGenerativeAI

GEMINI_MODEL = os.getenv("GEMINI_MODEL")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

llm = ChatGoogleGenerativeAI(
    model = GEMINI_MODEL,
    api_key = GEMINI_API_KEY
)

async def call_model(state: AgentState):
    messages = state["messages"]
    response = await llm.ainvoke(messages)
    return {"messages": [response]}