# Multi-Data RAG Ingestion and Retrieval System

A modular Retrieval-Augmented Generation (RAG) ingestion and retrieval application designed to process structured and unstructured data, apply multiple chunking strategies, generate embeddings, and perform semantic search using ChromaDB.

## Overview

This project provides a centralized pipeline for ingesting documents in multiple formats, transforming them into meaningful chunks, generating vector embeddings, and retrieving relevant information through semantic similarity search.

The application follows a modular architecture with a **Streamlit frontend** and a **FastAPI backend**, communicating through REST APIs.

## Key Features

- **Multi-format Document Ingestion:** Supports PDF, DOCX, TXT, Markdown, CSV, JSON, Excel, Python, Java, and image files.
- **Multiple Chunking Strategies:**
  - Recursive character-based chunking
  - Markdown header-based chunking
  - Syntax-aware code chunking
- **Configurable Chunking:** Customize chunk size and chunk overlap.
- **Multiple Embedding Models:**
  - `all-MiniLM-L6-v2`
  - `all-mpnet-base-v2`
  - `BAAI/bge-small-en-v1.5`
- **Vector Database:** Uses ChromaDB for storing and managing document embeddings.
- **Separate Collections:** Maintains separate ChromaDB collections for different embedding models.
- **Semantic Retrieval:** Retrieves relevant chunks using vector similarity search.
- **Metadata Filtering:** Supports filtering based on document type, source, and programming language.
- **Image Text Extraction:** Uses EasyOCR for extracting text from image files.
- **REST API Integration:** FastAPI exposes backend functionality to the Streamlit frontend.

## Architecture

The application follows a modular client-server architecture.

```text
                 Streamlit Frontend
                       |
                       |
                 API Client
                       |
                  REST APIs
                       |
                 FastAPI Backend
                       |
          +------------+------------+
          |            |            |
       Ingestion    Chunking     Retrieval
       Pipeline     Strategies   Pipeline
          |            |            |
          +------------+------------+
                       |
                 Embedding Models
                       |
                    ChromaDB
                       |
                Semantic Search
```

### Technology Stack

| Component | Technologies |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| Programming Language | Python |
| Document Processing | PyPDF, DOCX, Pandas, OpenPyXL |
| Image Processing | EasyOCR |
| Chunking | Recursive and syntax-aware chunking |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| API Communication | REST API |

## Project Structure

```text
Rag_Ingestion/
│
├── app.py
│
├── backend/
│   ├── api.py
│   ├── config.py
│   │
│   ├── chunking/
│   ├── embedding/
│   ├── ingestion/
│   ├── models/
│   ├── pipeline/
│   ├── preprocessing/
│   ├── retrieval/
│   ├── routers/
│   ├── services/
│   ├── uploads/
│   └── vectordb/
│
├── frontend/
│   └── api_client.py
│
├── utils/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/saisaketh12/Multi-data-Rag-Ingestion.git
```

Navigate to the project directory:

```bash
cd Multi-data-Rag-Ingestion
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
```

Activate the environment on Windows:

```powershell
myenv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI Backend

Open a terminal and execute:

```bash
uvicorn backend.api:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Start the Streamlit Frontend

Open another terminal, activate the virtual environment, and execute:

```bash
streamlit run app.py
```

The Streamlit application will be available at:

```text
http://localhost:8501
```

## Application Workflow

1. Upload documents through the Streamlit interface.
2. Select the required chunking strategy and configure chunk parameters.
3. Process documents through the ingestion pipeline.
4. Generate vector embeddings using the selected embedding model.
5. Store embeddings and associated metadata in ChromaDB.
6. Perform semantic retrieval using similarity search.
7. Apply metadata filters to refine retrieval results.

## Future Enhancements

- Docker-based containerization and deployment.
- Cloud deployment and scalable storage.
- Advanced retrieval strategies and retrieval evaluation.
- Integration with LLMs for context-aware question answering.

## Author

**Sai Saketh Atluri**

GitHub: [@saisaketh12](https://github.com/saisaketh12)

---

*This project focuses on modular document ingestion, embedding generation, vector storage, and semantic retrieval.*