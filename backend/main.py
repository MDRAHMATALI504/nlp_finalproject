import os
import shutil
from fastapi import FastAPI, UploadFile, File
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline

app = FastAPI()

# 1. Setup Vector DB Path
CHROMA_PATH = "chroma_db"

# 2. Initialize Models (Downloads on first run - might take a minute)
print("Loading Models...")
embedding_function = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Using a small model (LaMini) to fit in memory
pipe = pipeline("text2text-generation", model="MBZUAI/LaMini-Flan-T5-77M", max_length=512)
local_llm = HuggingFacePipeline(pipeline=pipe)
print("Models Loaded.")

@app.post("/ingest")
async def ingest_docs(file: UploadFile = File(...)):
    # Save uploaded file temporarily
    file_location = f"temp_{file.filename}"
    with open(file_location, "wb+") as file_object:
        file_object.write(file.file.read())

    # Load and Split PDF
    loader = PyPDFLoader(file_location)
    documents = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = text_splitter.split_documents(documents)

    # Embed and Store in ChromaDB
    # We use a local directory for persistence in this example
    db = Chroma.from_documents(chunks, embedding_function, persist_directory=CHROMA_PATH)
    db.persist()
    
    # Cleanup
    os.remove(file_location)
    
    return {"status": "success", "chunks": len(chunks)}

@app.post("/ask")
async def ask_question(query: str):
    # Load DB
    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embedding_function)
    
    # Retrieve context (Semantic Search)
    results = db.similarity_search(query, k=3)
    context_text = "\n\n".join([doc.page_content for doc in results])
    
    # Augment Query with Context (RAG)
    prompt = f"Use the following pieces of context to answer the question at the end.\n\nContext: {context_text}\n\nQuestion: {query}\nAnswer:"
    
    # Generate Answer
    response = local_llm.invoke(prompt)
    
    return {"answer": response, "context": context_text}