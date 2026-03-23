import os
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma # <-- UPDATED: No more warnings!
from langchain_huggingface import HuggingFaceEmbeddings

print("🚀 Starting Enterprise Data Pipeline...")

print("📥 Scanning the './data' folder for PDFs...")
loader = PyPDFDirectoryLoader("./data")
documents = loader.load()

if not documents:
    print("🚨 ERROR: No PDFs found in the 'data' folder. Please add some!")
    exit()

print(f"📄 Found {len(documents)} total pages of text.")

print("✂️ Chunking documents to prevent LLM memory overload...")
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,    
    chunk_overlap=200   
)
chunks = text_splitter.split_documents(documents)
print(f"🧩 Chopped the pages into {len(chunks)} intelligent chunks.")

print("🧠 Converting text to math and saving to ChromaDB...")
embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

vector_database = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    persist_directory="./chroma_db"
)
print("✅ Enterprise Database Build Complete!")