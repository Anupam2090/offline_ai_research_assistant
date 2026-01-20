# 🧠 Offline AI Research Assistant
*Privacy-Preserving RAG-Based AI System for Students & PhD Aspirants*

---

## Overview

The **Offline AI Research Assistant** is a local AI system that helps students and PhD aspirants interact with academic research papers. Users can upload PDF research papers and ask domain-specific academic questions. The system retrieves relevant content from the paper and generates grounded answers using a local Large Language Model (LLM).

The system works **completely offline** using **Ollama**, ensuring:
- Data privacy
- No API cost
- Independence from internet connectivity

---

## Key Objectives

- Assist academic research reading and comprehension
- Reduce hallucinations using document-grounded answers
- Enable offline AI usage for sensitive research data
- Demonstrate a practical **Retrieval-Augmented Generation (RAG)** system

---

## Core Concept: Retrieval-Augmented Generation (RAG)

Traditional LLMs generate answers purely from their training data, which can lead to hallucinations.  
**RAG enhances LLMs by grounding answers in external documents.**

### RAG Workflow Used in This Project

PDF Document
↓
Text Extraction
↓
Text Chunking
↓
Vector Embeddings
↓
Vector Similarity Search (FAISS)
↓
Relevant Context Retrieval
↓
Prompt Construction
↓
Offline LLM (Ollama)
↓
Final Answer


This ensures that **answers are strictly based on the uploaded research paper**.

---

## System Architecture

┌──────────────────┐
│ Streamlit UI │
│ (Frontend) │
└────────┬─────────┘
│ HTTP Requests
┌────────▼─────────┐
│ Flask Backend │
│ (API Layer) │
└────────┬─────────┘
│
┌────────▼─────────┐
│ Knowledge Base │
│ (PDF + FAISS) │
└────────┬─────────┘
│
┌────────▼─────────┐
│ Ollama LLM │
│ (Offline) │
└──────────────────┘


---

## Project Structure

offline_ai_research_assistant/
│
├── backend/
│ ├── app.py # Flask app entry point
│ ├── config.py # Ollama configuration
│ │
│ ├── api/
│ │ └── routes.py # API routes (/upload, /ask)
│ │
│ ├── ai_engine/
│ │ ├── ollama_client.py # LLM query handler
│ │ ├── prompt_engine.py # Prompt construction
│ │ └── response_guard.py # Answer validation
│ │
│ └── knowledge_base/
│ ├── pdf_loader.py # PDF text extraction
│ ├── text_chunker.py # Chunking logic
│ ├── embeddings.py # Text embeddings
│ └── vector_store.py # FAISS vector index
│
├── frontend/
│ └── streamlit_app.py # Streamlit UI
│
├── data/
│ ├── uploaded_papers/ # Uploaded PDFs
│ └── vector_db/ # Reserved for persistent vector storage
│
├── requirements.txt
└── README.md


---

## Tools & Technologies

### Backend
- **Flask** – REST API
- **FAISS** – Vector similarity search
- **SentenceTransformers** – Semantic embeddings
- **PyMuPDF (fitz)** – PDF text extraction
- **NumPy** – Vector operations
- **Requests** – HTTP communication

### Frontend
- **Streamlit** – Simple interactive UI

### AI Engine
- **Ollama** – Offline LLM inference  
  Supported models: `mistral`, `llama3`, `mixtral`, etc.

---

## How the Code Works (Conceptual Flow)

### 1. PDF Upload (`/upload`)
- PDF is saved to `data/uploaded_papers`
- Text is extracted using PyMuPDF
- Text is split into overlapping chunks
- Embeddings are generated
- FAISS index is created **in memory**

### 2. Question Answering (`/ask`)
- User question is embedded
- FAISS retrieves top-K relevant chunks
- Retrieved chunks are injected into prompt
- Ollama generates answer using context
- Response is validated and returned

---

## Why is `vector_db/` Empty?

Currently, FAISS is used **in-memory**, meaning:
- Vectors exist only while the server is running
- No files are written to disk

The `vector_db/` folder is reserved for **future upgrades**, such as:
- Persistent FAISS index storage
- Multi-document knowledge base
- Faster reload without reprocessing PDFs

---

## How to Run the Project

### 1. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
2. Install Dependencies
pip install -r requirements.txt
3. Start Ollama
ollama run mistral
4. Start Backend
python backend/app.py
5. Start Frontend
streamlit run frontend/streamlit_app.py
Offline & Privacy Benefits
No cloud APIs

No data leakage

Suitable for confidential research

Works without internet

Future Enhancements
Persistent vector database

Section-aware chunking (Abstract, Methodology, etc.)

Citation-aware answers

Multi-PDF support

Evaluation metrics for accuracy

Research paper publication

Academic Value
This project demonstrates:

Practical NLP system design

RAG architecture implementation

Offline AI deployment

Ethical & privacy-preserving AI

Suitable for:

MSc / MTech projects

PhD proposals

Research publications

Teaching demonstrations

License
This project is intended for educational and research purposes.

Acknowledgement
Inspired by modern RAG systems and offline AI research tools, this project aims to make AI-assisted research accessible, ethical, and affordable.

Author: Anupam Bera


