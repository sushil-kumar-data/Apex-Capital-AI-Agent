# 🏦 Enterprise Financial RAG Copilot

## 📌 Architecture Overview
This project is a localized Retrieval-Augmented Generation (RAG) pipeline designed for Institutional Asset Management. It solves the "dark data" problem in finance by allowing analysts to query dense, multi-page Quarterly Strategy Reports (QSRs), Compliance Logs (EMIR/ASIC), and Portfolio Exposure metrics using natural language. 

By utilizing mathematical semantic search rather than traditional keyword matching, the Copilot can instantly aggregate specific financial metrics (e.g., AUM, FX Derivative exposure, Sector rotations) across massive documents with zero hallucination.

## ⚙️ The Tech Stack (Decoupled & Model-Agnostic)
* **Orchestration:** LangChain
* **Vector Database:** ChromaDB (Local equivalent to Databricks Vector Search)
* **Embeddings Model:** HuggingFace `all-MiniLM-L6-v2` (Sentence Transformers)
* **Inference Engine (LLM):** Meta Llama-3.3 (70B) via Groq API (Hot-swappable architecture)
* **Language:** Python 3.13

## 🧠 Pipeline Execution Flow
1. **Data Ingestion:** Raw unstructured financial reports are ingested and processed through a `RecursiveCharacterTextSplitter` to optimize context windows.
2. **Vectorization:** Text chunks are translated into high-dimensional vectors capturing semantic financial meaning.
3. **Storage:** Vectors are stored in a persistent local ChromaDB instance.
4. **Retrieval & Generation:** User queries undergo semantic search to extract the highest-relevance context chunks. The context is injected into a strict system prompt and processed by Llama-3.3 to generate a mathematically grounded, highly professional summary.

## 🚀 Key Enterprise Features
* **Strict Context Bounding:** The LLM is strictly instructed via prompt engineering to output *"I do not have that information"* if the data is not in the vector store, completely eliminating financial hallucination risk.
* **API Redundancy:** The architecture is designed to be model-agnostic, allowing for instant hot-swapping between Google Gemini, OpenAI, or open-source models (Llama) in the event of vendor quota exhaustion.
* **Data Privacy:** Embedding generation happens 100% locally on-device, ensuring proprietary client data is never leaked during the vectorization phase.