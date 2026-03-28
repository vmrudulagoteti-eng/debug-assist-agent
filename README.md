🧠 Agentic AI Log Analyzer (Agentic RAG + MCP)

A production-ready GenAI log analyzer built with Agentic RAG, designed to analyze large log files, identify errors, and suggest reliable fixes by combining local embeddings, vector search, human feedback memory, and optional LLM reasoning.

This project demonstrates how to evolve from pipeline RAG to a fully agent-driven architecture using MCP-style tools.

🚀 Key Features

    Agentic RAG architecture
        LLM agent plans actions instead of following a fixed pipeline
        Uses a reason → act → observe → replan loop
    Local embeddings (offline-friendly)
        Hugging Face all-mpnet-base-v2
        No OpenAI key required for retrieval
    FAISS vector similarity search
        Fast clustering of similar log errors
        Persistent vector store
    Human feedback memory
        Verified fixes stored in feedback.json
        Reused before invoking an LLM
    Optional LLM fallback
        GPT-4o used only when no reliable match is found
        Cost-efficient and explainable
    MCP-style tool exposure
        Retrieval, memory, and generation exposed as tools
        Enables autonomous agent behavior
    FastAPI-based service
        Clean REST API
        Agent-first endpoint

🧠 What Makes This Agentic RAG?

Traditional RAG follows a fixed flow:

    Retrieve → Prompt → Generate

This system is agent-driven:

    Goal →
    Agent plans →
    Retrieve (if useful) →
    Observe →
    Replan →
    Generate (if needed) →
    Persist learning →
    Stop

The LLM decides:

    whether to retrieve
    which tool to use
    when to stop
    when to escalate to generation

🏗 Architecture Overview
Core Components
Component	Responsibility
Agent Controller	Planning, decision-making, stop conditions
MCP Server	Tool registry and execution
FAISS Store	Vector similarity search
Feedback Store	Human-verified solutions
LLM Client	Optional reasoning & generation
FastAPI	API layer

📁 Folder Structure

    debug-assistant-api/
    │
    ├── app/
    │   ├── main.py                # FastAPI entrypoint
    │
    │   ├── api/
    │   │   └── agent_routes.py    # Agent-first API endpoint
    │
    │   ├── agent/
    │   │   ├── controller.py      # Agent decision loop (Planner)
    │   │   ├── llm_client.py      # GPT-4o planner
    │   │   └── mcp_client.py      # MCP tool caller
    │
    │   ├── mcp/
    │   │   ├── server.py          # MCP tool registry
    │   │   └── tools.py           # FAISS / feedback / LLM tools
    │
    │   ├── retrieval/
    │   │   ├── embeddings.py      # all-mpnet-base-v2
    │   │   └── faiss_store.py
    │
    │   ├── feedback/
    │   │   └── feedback_store.py  # feedback.json persistence
    │
    │   └── cache/
    │       └── sqlite_cache.py    # Optional short-term cache
    │
    ├── data/
    │   ├── faiss.index
    │   └── feedback.json
    │
    ├── requirements.txt
    ├── README.md
    └── .env

🧪 How the Agent Works

    1. Receives a goal: analyze log and find the best fix
    2. Plans next action using LLM
    3. Calls tools via MCP:
         * FAISS lookup
         * Feedback memory lookup
         * LLM generation (optional)
    7. Observes results
    8. Replans or stops
    9. Persists verified knowledge

🔧 Installation

    `pip install -r requirements.txt`

Optional: Enable GPT-4o

    `export OPENAI_API_KEY=your_key_here`

(Embeddings and retrieval work fully offline.)

▶️ Run the Application

    uvicorn app.main:app --reload

📡 API Endpoints

Analyze Logs (Agentic)
    
    POST /agent/analyze

    Input: Log file
    Output: Diagnosis, remediation, confidence, agent steps

MCP Tool Execution (Internal)

    POST /mcp/call

Used internally by the agent to invoke tools.

💡 Why This Design

    Pros
        Cost-efficient (LLM used only when needed)
        Modular and extensible
        Learns over time without fine-tuning
        Clear decision traceability
        Agent-ready architecture
    Cons
        More complex than pipeline RAG
        Requires careful tool design
        Agent debugging can be harder
        
❓ Is Fine-Tuning Required?

    No.
    
    This system improves via:
    
    Vector similarity
    Human feedback memory
    Agent planning
    
    Fine-tuning (e.g., LoRA) is optional and not required.

📌 Use Cases

    SRE / DevOps log analysis
    Incident triage assistants
    Internal debugging tools
    Learning agentic AI architectures

🤝 Credits & Disclosure

    This project was built as a learning exercise with AI assistance (ChatGPT) for:
    
    Design iteration
    Code scaffolding
    Documentation refinement
    
    All architectural decisions, integration, and validation were performed by the author.

📜 License

MIT License

⭐️ If You Found This Useful
Star the repo ⭐
Share feedback
Suggest improvements

🔚 Summary

    This project demonstrates how to build a real Agentic RAG system, not just a prompt-based demo — combining retrieval, memory, tools, and planning into a coherent, production-ready architecture.