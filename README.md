# 🧠 AI Leadership Insight & Decision Agent

## Overview

This project implements an AI-powered assistant designed for company leadership to extract insights from internal documents and answer strategic questions. The system follows a Retrieval-Augmented Generation (RAG) approach to ensure answers are grounded strictly in company data.

The solution is built using Python, FastAPI, LanceDB, and Google Gemini models for embeddings and reasoning.

---

## Objective

The goal is to build an intelligent system that can:

* Ingest company documents such as reports and strategy notes
* Understand and process the content
* Retrieve relevant information based on a query
* Generate concise, factual answers for leadership

Example questions:

* What is our current revenue trend?
* Which departments are underperforming?
* What risks were identified in the last quarter?

---

## System Architecture

The system follows a modular pipeline:

User → FastAPI → Agent → Retriever → Vector DB → Embeddings → Documents

---

## Core Components

### 1. FastAPI Server (`main.py`)

Acts as the entry point for the system.

Responsibilities:

* Accepts document uploads via `/ingestion`
* Handles user queries via `/ask`
* Triggers ingestion pipeline
* Maintains a reusable agent instance

Endpoints:

* `POST /ingestion` → Upload and process documents
* `GET /ask?q=...` → Ask leadership questions
* `GET /` → Health check

---

### 2. Document Ingestion (`ingest.py`)

Responsible for processing and storing documents.

Steps:

1. Reads files from the data directory
2. Supports:

   * PDF using PyPDF
   * DOCX using python-docx
3. Extracts raw text
4. Splits text into chunks (default: 500 characters)
5. Generates embeddings for each chunk
6. Stores embeddings in LanceDB

Output:

* Structured dataset with:

  * chunk ID
  * text
  * embedding vector

---

### 3. Embedding Layer (`embeddings.py`)

Handles conversion of text into vector representations.

* Uses Google Gemini embedding model
* Converts each text chunk into a dense vector
* These vectors are used for semantic search

---

### 4. Vector Database (`LanceDB`)

Stores document embeddings for efficient retrieval.

Why LanceDB:

* Lightweight and local
* Fast vector similarity search
* Easy integration with Python

Data stored:

* id
* text
* embedding

---

### 5. Retriever (`retriever.py`)

Responsible for semantic search.

Workflow:

1. Converts user query into embedding
2. Searches LanceDB for similar vectors
3. Returns top-k relevant chunks

This ensures the system retrieves only contextually relevant information.

---

### 6. AI Agent (`agent.py`)

The core intelligence layer.

Built using:

* Gemini LLM
* Tool-based architecture

Features:

* Uses retrieval as a tool
* Enforces strict grounding:

  * Must use retrieved context
  * Cannot hallucinate
* Produces:

  * concise answers
  * leadership insights
  * risk and trend highlights

---

## End-to-End Flow

1. User uploads a document
2. System extracts and chunks text
3. Embeddings are generated
4. Data stored in LanceDB
5. User asks a question
6. Query converted to embedding
7. Relevant chunks retrieved
8. Agent generates answer using retrieved context

---

## Supported File Types

* PDF (`.pdf`)
* Word documents (`.docx`)

---

## Setup Instructions

### 0. Clone the repository

```bash
    git clone https://github.com/Bhavanikumar1509/DocumentAgent.git
    cd DocumentAgent
```

### 1. Create environment

``` bash
    pip install uv
    uv init
    uv sync
```
This will:

Create a virtual environment (.venv)

Install dependencies from pyproject.toml

### Activate virtual environment
``` bash
    source .venv/bin/activate
```

### 3. Configure environment variables

Create a `.env` file:

``` bash
    GOOGLE_API_KEY=your_api_key
    EMBEDDING_MODEL=gemini-embedding-001
    GEMINI_MODEL=gemini-2.5-flash-lite
```

---

## Running the Application

``` bash
uv run main.py
```

Server will start at:

```
http://localhost:7017
```

---

## API Usage

### Upload Document

```
POST /ingestion
```

### Ask Question

```
GET /ask?q=Your question here
```

---

## Design Decisions

* Lightweight parsing (PyPDF, python-docx) instead of heavy NLP libraries
* Local vector database for simplicity and speed
* Tool-based agent to enforce grounded answers
* Simple chunking strategy for fast processing

---


## Validation

To validate the system:

1. Prepare a set of sample questions and their expected answers based on the ingested documents.
2. Use the `/ask` endpoint to query the system with the sample questions:

   ```bash
        curl "http://localhost:7017/ask?q=Your question here"
   ```
---

## Limitations

* Overwrites database on each ingestion
* No metadata filtering
* Basic chunking strategy
* Synchronous ingestion (blocking)

---

## Assumptions
* The project is designed to work with .pdf and .docx files containing company documents.
* A valid Google API key is required to generate embeddings using the Gemini model.
*The system assumes that the uploaded documents contain structured text that can be chunked into meaningful sections.
*The database is overwritten during each ingestion process.

---

## Future Improvements

* Incremental ingestion
* Async/background processing
* Hybrid search (keyword + vector)
* Metadata-aware retrieval
* Better chunking (semantic splitting)
* Evaluation metrics for answer quality

---

## Summary

This system demonstrates a complete RAG pipeline:

* Document ingestion
* Semantic search
* Context-aware answer generation

It is designed to be simple, scalable, and extensible for real-world enterprise use cases.
