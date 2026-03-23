# 🏦 Apex Capital AI Agent: Enterprise RAG Pipeline

## 📌 Executive Summary
A production-ready, Agentic Retrieval-Augmented Generation (RAG) system built for the financial sector. This Copilot utilizes a LangGraph agentic router to intelligently decide whether to query a local Vector Database (for proprietary institutional reports) or search the live web (for real-time stock prices), all while enforcing strict compliance guardrails.

## 🏗️ Architecture & Tech Stack
* **Orchestration Framework:** LangChain & LangGraph (`create_react_agent`)
* **Large Language Model (LLM):** Llama-3.3-70b-versatile (via Groq API for ultra-low latency)
* **Vector Database:** ChromaDB (Persistent local storage)
* **Embeddings:** HuggingFace (`all-MiniLM-L6-v2`)
* **Live Web Tool:** DuckDuckGo Search API
* **Frontend UI:** Streamlit

## 🚀 Key Enterprise Features
1. **Intelligent Tool Routing:** The Agent autonomously reads the user query and selects the appropriate tool (Local DB vs. Live Web).
2. **Stateful Conversational Memory:** Implemented message-passing via LangGraph to eliminate "LLM Amnesia," allowing the bot to handle complex, multi-turn follow-up questions.
3. **Strict Compliance Guardrails:** System prompts are engineered with a "Syntax Firewall" and strict domain boundaries. The bot will outright refuse prompt-injection attacks and non-financial queries to ensure zero corporate liability.
4. **Zero-Hallucination Tool Calling:** LLM temperature is locked to `0.0` to ensure mathematically precise internal JSON tool execution.

## 🧪 Validated Test Cases
* **Deep Local Retrieval:** Successfully extracts specific YoY growth metrics from complex 100+ page BCG Capital Markets PDF reports.
* **Contextual Recall:** Capable of summarizing drivers for specific financial metrics referenced multiple turns prior in the chat history.
* **Real-Time Data:** Successfully routes out to the internet to fetch current ticker prices (e.g., NVDA, MSFT) when data falls outside the local context window.

## 💻 Run Locally
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Add your Groq API key to a `.env` file (`GROQ_API_KEY=your_key`).
4. Run the ingestion script to populate ChromaDB: `python 3_ingest.py`
5. Launch the UI: `python -m streamlit run 5_app.py`