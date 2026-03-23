import streamlit as st
import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.tools import create_retriever_tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langgraph.prebuilt import create_react_agent # THE NEW ENTERPRISE STANDARD

# --- SECURITY ---
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("🚨 CRITICAL ERROR: Could not find GROQ_API_KEY in the .env file!")
    st.stop()
os.environ["GROQ_API_KEY"] = api_key

# --- UI CONFIGURATION ---
st.set_page_config(page_title="Apex Capital Copilot", page_icon="🏦", layout="centered")
st.title("🏦 Apex Capital AI Agent")
st.markdown("Enterprise Agentic RAG - Powered by Llama 3.3, ChromaDB & Web Search")
st.markdown("---")

# --- PERFORMANCE CACHING ---
@st.cache_resource
def load_database():
    embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    return Chroma(persist_directory="./chroma_db", embedding_function=embedding_model)

vector_database = load_database()

# --- CHAT MEMORY (Statefulness) ---
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({"role": "assistant", "content": "Hello Sushil! I am the Apex Capital AI Agent. I have access to our internal reports and the live internet. How can I assist you today?"})

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- THE AGENTIC ENGINE ---
def generate_agent_response(user_query):
    # 1. Equip the Tools
    retriever = vector_database.as_retriever(search_kwargs={"k": 5})
    apex_tool = create_retriever_tool(
        retriever, 
        "apex_financial_database", 
        "Use this tool FIRST for ANY questions about Apex Capital, Q4 strategy, AUM, or internal reports."
    )
    web_tool = DuckDuckGoSearchRun(
        name="live_web_search",
        description="Use this tool ONLY if the user asks for current live data (like today's stock prices) or real-world events."
    )
    tools = [apex_tool, web_tool]

    # 2. Wake up the LLM (Using the current flagship model, temperature 0 for stability)
    llm = ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0.0)

    # 3. The Enterprise Agent Prompt
    system_prompt = """
    You are Apex, an elite, highly professional Financial AI Agent for Apex Capital.
    
    STRICT RULES:
    1. Be helpful, clear, direct, and professional. 
    2. Mirror the user's level of brevity. Do not over-explain unless asked.
    3. Use your tools intelligently. Do NOT guess financial data. 
    4. NEVER tell unprompted jokes. Keep emojis minimal.
    5. Refuse to answer non-financial requests (e.g., coding, recipes, history).
    """

    # 4. Build the Modern LangGraph Agent (NO BRITTLE PARAMETERS!)
    agent_executor = create_react_agent(llm, tools)

    # 5. Translate Streamlit Memory to LangGraph Memory
    # We inject the System Rules as the absolute first thought in its brain!
    chat_history = [SystemMessage(content=system_prompt)]
    
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            chat_history.append(HumanMessage(content=msg["content"]))
        else:
            chat_history.append(AIMessage(content=msg["content"]))
            
    # Add the brand new question to the memory list
    chat_history.append(HumanMessage(content=user_query))

    # 6. Run the Agent
    response = agent_executor.invoke({"messages": chat_history})
    
    # LangGraph returns a list of all messages. We just want the very last one!
    return response["messages"][-1].content

# --- CHAT INPUT ---
if user_query := st.chat_input("Ask about internal data or live market prices..."):
    
    st.chat_message("user").markdown(user_query)
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    with st.chat_message("assistant"):
        with st.spinner("Agent is analyzing and routing your request... 🧠"):
            # We pass the query to our new Agent
            answer = generate_agent_response(user_query)
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})