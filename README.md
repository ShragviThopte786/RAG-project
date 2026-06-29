# RAG-Based PDF Question Answering System

A Retrieval-Augmented Generation (RAG) application built in Python that ingests PDF documents, creates semantic embeddings, stores them in a FAISS vector database, and answers user questions using **Llama 3.2** running locally through **Ollama**.

---

## Project Overview

This project demonstrates a complete Retrieval-Augmented Generation (RAG) pipeline capable of answering questions based solely on the content of uploaded PDF documents.

Instead of relying on the Large Language Model's pretrained knowledge, the application retrieves the most relevant information from the ingested documents and provides grounded, context-aware responses.

The system is designed to work with **any type of PDF**, including:

- Technical Documentation
- Research Papers
- Company Policies
- Product Manuals
- Educational Books
- Reports
- Legal Documents

---

## Features

- PDF document ingestion
- Automatic text extraction
- Intelligent text chunking
- Semantic embeddings using Sentence Transformers
- FAISS vector database
- Context-aware question answering
- Local LLM inference using Ollama
- Multi-document support
- View specific PDF pages
- Summarize pages
- Explain pages in simple language
- Display loaded documents
- Source citation for every response

---

# Project Structure

```
RAG-project/
│
├── data/
│   ├── python_for_everybody.pdf
│   ├── data_science_python.pdf
│
├── vectorstore/
│
├── ingest.py
├── embed.py
├── chatbot.py
├── app.py
├── requirements.txt
└── README.md
```

---

# Technologies Used

## Python

The core programming language used to build the project.

Responsible for:

- PDF processing
- Data preprocessing
- Embedding generation
- Vector search
- User interaction
- LLM integration

---

## LangChain

LangChain is used to build the RAG pipeline.

Components used:

### PyPDFLoader

Extracts text from PDF documents page by page.

```python
from langchain_community.document_loaders import PyPDFLoader
```

---

### RecursiveCharacterTextSplitter

Splits documents into overlapping chunks.

Example:

```python
chunk_size = 1000
chunk_overlap = 200
```

Chunking improves retrieval accuracy while preserving context.

---

## Sentence Transformers

Embedding model used:

```
sentence-transformers/all-MiniLM-L6-v2
```

Purpose:

Convert text into vector embeddings representing semantic meaning.

---

## FAISS

Facebook AI Similarity Search (FAISS) is used as the vector database.

Responsibilities:

- Store document embeddings
- Perform semantic similarity search
- Retrieve relevant document chunks efficiently

---

## Ollama

Runs Large Language Models locally.

Advantages:

- No cloud APIs
- Works offline
- Free to use
- Privacy-friendly

---

## Llama 3.2

LLM used for response generation.

Model:

```
llama3.2
```

Responsibilities:

- Understand retrieved context
- Generate natural language responses
- Summarize information
- Explain document content

---

# RAG Pipeline

```
PDF Documents
        │
        ▼
PDF Loading
(PyPDFLoader)
        │
        ▼
Text Chunking
(RecursiveCharacterTextSplitter)
        │
        ▼
Embedding Generation
(all-MiniLM-L6-v2)
        │
        ▼
FAISS Vector Database
        │
        ▼
User Question
        │
        ▼
Question Embedding
        │
        ▼
Similarity Search
        │
        ▼
Retrieve Relevant Chunks
        │
        ▼
Prompt Construction
        │
        ▼
Llama 3.2 (Ollama)
        │
        ▼
Generated Answer
```

---

# Installation

## Clone the repository

```bash
git clone <repository-url>
cd RAG-project
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download:

https://ollama.com/

Pull the model:

```bash
ollama pull llama3.2
```

Verify installation:

```bash
ollama list
```

---

# Usage

## Step 1

Add PDF files to the **data/** folder.

Example:

```
data/
    company_policy.pdf
    handbook.pdf
    research_paper.pdf
```

---

## Step 2

Extract document text.

```bash
python ingest.py
```

---

## Step 3

Generate embeddings and create the FAISS vector database.

```bash
python embed.py
```

---

## Step 4

Launch the chatbot.

```bash
python chatbot.py
```

---

# Example Commands

### List loaded documents

```
list documents
```

---

### Ask questions

```
What is data science?

What is Python?

What are the company leave policies?

Explain the installation procedure.
```

---

### Show a page

```
show python_for_everybody page 5
```

---

### Summarize a page

```
summarize python_for_everybody page 5
```

---

### Explain a page

```
explain data_science_python page 12
```

---

### Exit

```
exit
```

---

# Workflow

When new PDFs are added:

```
Add PDF
      │
      ▼
python ingest.py
      │
      ▼
python embed.py
      │
      ▼
python chatbot.py
```

If no new PDFs are added:

```
python chatbot.py
```

is sufficient.

---

# Sample Interaction

```
Question:
What is data science?

Retrieved Chunks:
- data_science_python.pdf (Page 4)
- python_for_everybody.pdf (Page 3)

Answer:

Data science is the process of extracting meaningful insights from data to make predictions and support decision-making. It combines programming, mathematics, and statistics to analyze data effectively.

Sources Used:
- data_science_python.pdf (Page 4)
```

---

# Future Improvements

Potential enhancements include:

- Web-based interface using Streamlit or Flask
- Drag-and-drop PDF upload
- Support for DOCX and TXT files
- Persistent chat history
- Metadata filtering
- Hybrid search (keyword + semantic)
- OCR support for scanned PDFs
- Automatic document updates
- Multi-user support
- Conversation memory

---

# Learning Outcomes

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG)
- PDF document processing
- Semantic embeddings
- Vector databases
- Similarity search
- Prompt engineering
- Local LLM deployment
- LangChain integration
- End-to-end AI application development

---

# Author

Developed as a Python-based Retrieval-Augmented Generation (RAG) project using LangChain, FAISS, Sentence Transformers, Ollama, and Llama 3.2.
