import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

def search_financial_database(user_question):
    print(f"\nUser Question: '{user_question}'")
    
    print("Step 1: Waking up the Embedding Model...")
    # CRITICAL ARCHITECT RULE: You MUST use the exact same model to search 
    # that you used to build the database, otherwise the math won't match!
    embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    print("Step 2: Connecting to the local Vector Database...")
    persist_directory = "./chroma_db"
    
    # Notice we don't use 'from_texts' here. We are loading the EXISTING database.
    vector_database = Chroma(
        persist_directory=persist_directory, 
        embedding_function=embedding_model
    )

    print("Step 3: Executing Mathematical Semantic Search...")
    # We ask the database to find the top 2 (k=2) most relevant chunks to our question.
    relevant_chunks = vector_database.similarity_search(user_question, k=2)
    
    print("\n" + "="*40)
    print("🏦 TOP MATCHING FINANCIAL DATA FOUND:")
    print("="*40)
    
    # We loop through the results and print them out
    for i, chunk in enumerate(relevant_chunks):
        print(f"\n--- Match #{i+1} ---")
        print(chunk.page_content)
        
    print("\n" + "="*40)

# EXECUTION BLOCK
if __name__ == "__main__":
    # Let's test the engine with a highly specific financial question!
    test_question = "Why do we have so much cash on hand right now?"
    search_financial_database(test_question)