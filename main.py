from langgraph.checkpoint.memory import MemorySaver # Para dev
# Ou from langgraph.checkpoint.postgres import PostgresSaver # Para prod

memory = MemorySaver()
app = workflow.compile(checkpointer=memory)

# Quando chegar mensagem do WhatsApp:
thread_id = "whatsapp_551199999999" # Use o telefone como ID
config = {"configurable": {"thread_id": thread_id}}

# O grafo vai carregar o histórico desse thread_id automaticamente!
output = await app.ainvoke(inputs, config=config)