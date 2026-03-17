import os
from dotenv import load_dotenv # NEW
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq

# --- ENTERPRISE SECURITY ---
load_dotenv() # This looks for the .env file and loads the key
# We no longer hardcode the key! 
# We just use os.getenv to grab it from your laptop's memory.
# This links your script to Groq's supercomputers. Do not upload this key to GitHub!
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

def run_apex_copilot(user_question):
    print(f"\n👤 User: '{user_question}'")
    print("⚙️ Step 1: Searching the local ChromaDB for context...")

    # 1. Load the Memory (Database)
    embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_database = Chroma(persist_directory="./chroma_db", embedding_function=embedding_model)
    
    # Retrieve the top 2 mathematical matches
    relevant_chunks = vector_database.similarity_search(user_question, k=2)
    
    # We take the text from those chunks and glue them together into one big paragraph
    context_text = "\n\n".join([chunk.page_content for chunk in relevant_chunks])
    
    print("🧠 Step 2: Waking up the Groq LLM Brain...")
    # 2. Load the Brain
    # temperature=0.1 means the AI will be highly mathematical and strict, not creative.
    llm = ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0.1)
    
    print("📝 Step 3: Generating final financial response...\n")
    print("=" * 60)
    
    # 3. Create the Enterprise Prompt (The Secret Sauce)
    # We forcefully inject the context_text and the user_question into these instructions.
    master_prompt = f"""
    You are an elite Financial AI Copilot for Apex Capital.
    Answer the user's question using ONLY the provided financial data below.
    If the data does not contain the answer, say "I do not have that information in my current reports."
    Do not make up any numbers or assume outside information. Be highly professional and concise.

    FINANCIAL DATA RETRIEVED:
    {context_text}

    USER QUESTION:
    {user_question}
    """
    
    # 4. Ask the LLM to process the Master Prompt
    response = llm.invoke(master_prompt)
    
    # Print the final generated answer!
    print("🤖 APEX COPILOT:")
    print(response.content)
    print("=" * 60)

# EXECUTION BLOCK
if __name__ == "__main__":
    # Let's ask it a complex question that requires it to read multiple data points!
    complex_question = "What is our Total AUM, and what did we do with our thermal coal assets in Q4?"
    run_apex_copilot(complex_question)