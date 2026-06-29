from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

import os

documents = []

for filename in os.listdir("data"):
    if filename.endswith(".pdf"):
        path = os.path.join("data", filename)

        print(f"Loading {filename}")

        loader = PyPDFLoader(path)
        pages = loader.load()

        documents.extend(pages)

print(f"\nTotal pages loaded: {len(documents)}")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(documents)

print(f"Total chunks created: {len(chunks)}")

print("\nLoading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Creating FAISS vector store...")

vectorstore = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)

vectorstore.save_local("vectorstore")

print("\nVector store saved successfully!")