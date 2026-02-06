
A estrutura de arquivos e pastas segue a seguinte lógica:

app/agent/
├── __init__.py
├── graph.py             # O "Maestro". Onde você conecta os nós e compila o grafo.
├── state.py             # O "Coração". Define a estrutura de dados (TypedDict).
├── prompts.py           # Seus system prompts centralizados.
│
├── nodes/               # As "Ações". Funções que fazem o trabalho.
│   ├── __init__.py
│   ├── chatbot.py       # Nó que chama a LLM (Gemini/GPT).
│   └── tools.py         # Nó que executa as ferramentas (se precisar customizar).
│
├── edges/               # A "Lógica de Decisão".
│   ├── __init__.py
│   └── routing.py       # Funções condicionais ("Devo ir para ferramenta ou responder?").
│
└── tools/               # As "Ferramentas" em si.
    ├── __init__.py
    ├── definitions.py   # Funções decoradas com @tool.
    └── whatsapp.py      # Lógica específica do Zap usada pelas tools.

app/
├── main.py              # O arquivo que liga tudo (FastAPI App)
│
├── core/                # Configurações do Servidor
│   ├── __init__.py
│   ├── config.py        # Variáveis de ambiente (Token Meta, Porta, etc)
│   └── security.py      # Validação de Assinatura (X-Hub-Signature)
│
├── schemas/             # Validação de Dados (Pydantic)
│   ├── __init__.py
│   └── whatsapp.py      # Modelos dos JSONs que o WhatsApp envia
│
└── api/                 # As Rotas (Endpoints)
    ├── __init__.py
    ├── deps.py          # Dependências (ex: verificar token)
    └── routes/
        ├── __init__.py
        ├── webhook.py   # O endpoint principal do WhatsApp
        └── health.py    # Endpoint para verificar se o server está vivo