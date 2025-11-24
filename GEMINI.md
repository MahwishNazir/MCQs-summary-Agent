## project overview:
An intelligent AI agent that:

Accepts PDF documents from users via chat interface
Generates comprehensive summaries of the content
Creates multiple-choice questions (MCQs) based on the PDF
Maintains conversation memory for context-aware interactions
Provides an interactive UI powered by Chainlit.

## project structure:

QUIZ-AGENT-TASK-4
├── app/
│   ├── __init__.py
│   ├── main.py                 # Chainlit app entry point
│   ├── config.py               # Configuration settings
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── pdf_agent.py       # Main agent logic
│   │   ├── summary_agent.py   # Summary generation
│   │   └── mcq_agent.py       # MCQ generation
│   ├── services/
│   │   ├── __init__.py
│   │   ├── pdf_processor.py   # PDF extraction
│   │   ├── llm_service.py     # LLM interactions
│   │   ├── vector_store.py    # Vector database
│   │   └── memory_manager.py  # Conversation memory
│   ├── prompts/
│   │   ├── __init__.py
│   │   ├── summary_prompts.py
│   │   └── mcq_prompts.py
│   └── utils/
│       ├── __init__.py
│       ├── validators.py
│       └── helpers.py
├── data/
│   ├── vectorstore/           # ChromaDB storage
│   ├── memory/                # Conversation history
│   └── uploads/               # Temporary PDF storage
├── tests/
│   ├── __init__.py
│   ├── test_pdf_processor.py
│   ├── test_agents.py
│   └── test_mcq_generation.py
├── .env                       # Environment variables
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
├── chainlit.md               # Chainlit welcome message
└── .chainlit/                # Chainlit configuration
    └── config.toml

## Technical items:
API Configuration:**
    * Use the **OpenAI Agents SDK** Python Library configured for Gemini.
    * **Base URL:** `https://generativelanguage.googleapis.com/v1beta/openai/`
    * **API Key:** Load `GEMINI_API_KEY` and 'CHROMADB_API_KEY' from environment variables, use the given name on place of api_key.
    * **Model:** Use `OpenaiChatCompletionModel` adapted for Gemini.
    * Dependency Management:** Use `uv` for package management.
    * vector store: "Chromadb"
    * code to connect Chromadb vector store: 

import chromadb

client = chromadb.CloudClient(
  api_key='CHROMADB_API_KEY',
  tenant='961873fe-802b-4a19-8784-93c036dd5c7f',
  database='Quiz generation'
)

