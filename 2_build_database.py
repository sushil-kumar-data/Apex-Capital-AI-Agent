import os
# UPDATED IMPORT: Using the modern LangChain text splitters library
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

def build_vector_database(file_path):
    print("Step 1: Reading the raw financial data...")
    # We use 'with open' again to safely read our anonymized Apex Capital report.
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            raw_text = file.read()
    except FileNotFoundError:
        print("Error: Could not find the file.")
        return

    print("Step 2: Slicing the document into chunks...")
    # OBJECT-ORIENTED PROGRAMMING: We are creating a "Splitter Object".
    # chunk_size=300 means each slice will be roughly 300 characters long.
    # chunk_overlap=50 means slices share 50 characters so we don't accidentally cut a sentence in half!
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=300, 
        chunk_overlap=50
    )
    
    # We hand our raw_text to the splitter, and it gives us back a list of chunks.
    text_chunks = text_splitter.split_text(raw_text)
    print(f"Created {len(text_chunks)} distinct text chunks.")

    print("Step 3: Downloading the Open-Source Embedding Model...")
    # We are using a free, highly powerful HuggingFace model to turn our text into math.
    # It runs 100% locally on your machine, so no data ever leaks to the internet.
    embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    print("Step 4: Building the ChromaDB Vector Store...")
    # This is the equivalent of creating a Databricks Delta Table, but locally!
    # We take our text chunks, pass them through the embedding model, and save them in a folder called 'chroma_db'.
    persist_directory = "./chroma_db"
    
    vector_database = Chroma.from_texts(
        texts=text_chunks, 
        embedding=embedding_model, 
        persist_directory=persist_directory
    )
    
    print("-" * 40)
    print("SUCCESS! Enterprise Vector Database built successfully.")
    print(f"Your mathematical data is safely stored in the '{persist_directory}' folder.")

# EXECUTION BLOCK
if __name__ == "__main__":
    target_file = "data/apex_capital_report.txt"
    build_vector_database(target_file)