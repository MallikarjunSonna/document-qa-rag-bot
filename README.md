# 📚 Document Q&A Bot using Retrieval-Augmented Generation (RAG)

## Overview

This project is a production-style Retrieval-Augmented Generation (RAG) based Document Question Answering System built using LangChain, OpenAI Embeddings, ChromaDB, and Streamlit.

The application allows users to ingest PDF, DOCX, and TXT documents, generate vector embeddings, store them in a persistent vector database, retrieve relevant document chunks using semantic search, and generate grounded answers using GPT-4o-mini.

This implementation follows modular AI Engineering practices with separate ingestion, chunking, embedding, retrieval, generation, and UI layers.

---

## Features

### Document Ingestion

* PDF Loader
* DOCX Loader
* TXT Loader
* Metadata Extraction

### Document Processing

* Recursive Character Text Splitting
* Configurable Chunk Size
* Configurable Chunk Overlap
* Metadata Preservation

### Embeddings & Vector Search

* OpenAI Embeddings (`text-embedding-3-small`)
* ChromaDB Persistent Vector Store
* Semantic Similarity Search

### Answer Generation

* GPT-4o-mini
* Context-Aware Responses
* Hallucination Reduction through RAG
* Source Citations

### User Interface

* Streamlit Web Application
* Confidence Scores
* Retrieved Chunks Viewer
* Source References
* Clean Modern Layout

---

## Architecture

```text
User Question
      │
      ▼
Retriever
(ChromaDB)
      │
      ▼
Relevant Chunks
      │
      ▼
Prompt Construction
      │
      ▼
GPT-4o-mini
      │
      ▼
Generated Answer
      │
      ▼
Source Citations
```

---

## Project Structure

```text
document_qa_bot/
│
├── data/
│
├── vector_store/
│
├── logs/
│
├── scripts/
│   ├── index_documents.py
│   ├── query_bot.py
│   ├── test_loader.py
│   ├── test_chunking.py
│   ├── test_openai.py
│   ├── test_retriever.py
│   └── test_qa.py
│
├── src/
│   ├── ingestion/
│   │   └── document_loader.py
│   │
│   ├── chunking/
│   │   └── text_splitter.py
│   │
│   ├── embeddings/
│   │   └── embedding_model.py
│   │
│   ├── vectorstore/
│   │   └── chroma_manager.py
│   │
│   ├── retrieval/
│   │   └── retriever.py
│   │
│   ├── generation/
│   │   └── qa_chain.py
│   │
│   ├── utils/
│   │   ├── config.py
│   │   └── logger.py
│   │
│   └── ui/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## Technology Stack

| Component              | Technology             |
| ---------------------- | ---------------------- |
| Language               | Python 3.12            |
| Framework              | LangChain              |
| LLM                    | GPT-4o-mini            |
| Embeddings             | text-embedding-3-small |
| Vector Database        | ChromaDB               |
| UI                     | Streamlit              |
| Environment Management | python-dotenv          |
| Logging                | Python Logging         |

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd document_qa_bot
```

### Create Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Git Bash

```bash
source venv/Scripts/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## Add Documents

Place your PDF, DOCX, and TXT files inside:

```text
data/
```

Example:

```text
data/
├── attention_is_all_you_need.pdf
├── retrieval_augmented_generation.pdf
├── llm_applications_overview.docx
├── prompt_engineering_guide.txt
└── vector_databases_explained.txt
```

---

## Index Documents

Generate embeddings and store them in ChromaDB:

```bash
python scripts/index_documents.py
```

Expected Output:

```text
Loaded documents
Created chunks
Stored chunks in ChromaDB
Indexing Completed Successfully
```

---

## Run Application

```bash
streamlit run app.py
```

The application will launch in your browser.

---

## Example Questions

* What is self-attention?
* What is retrieval augmented generation?
* Why are vector databases important?
* What are applications of large language models?
* Why is chunk overlap important?
* How does semantic search work?

---

## Sample Output

### Question

```text
What is self-attention?
```

### Answer

```text
Self-attention is an attention mechanism that relates different positions of a sequence to compute a contextual representation of the sequence.
```

### Sources

```text
attention_is_all_you_need.pdf
Page 1
Confidence: 92%
```

---

## RAG Pipeline

### Step 1 — Document Ingestion

Documents are loaded from PDF, DOCX, and TXT files.

### Step 2 — Chunking

Documents are split into smaller overlapping chunks.

```text
Chunk Size: 1000
Chunk Overlap: 200
```

### Step 3 — Embedding Generation

Each chunk is converted into vector embeddings using OpenAI Embeddings.

### Step 4 — Vector Storage

Embeddings are stored in ChromaDB for persistent retrieval.

### Step 5 — Retrieval

Relevant chunks are retrieved using semantic similarity search.

### Step 6 — Answer Generation

GPT-4o-mini generates an answer grounded in the retrieved context.

---

## Future Enhancements

* Hybrid Search (BM25 + Vector Search)
* Re-ranking Models
* Conversation Memory
* Multi-Document Chat
* User Authentication
* Cloud Deployment
* Document Upload Interface

---

## Interview Discussion Points

### Why RAG?

RAG allows large language models to access external knowledge without retraining or fine-tuning.

### Why Chunking?

Chunking helps fit large documents into the context window while preserving semantic meaning.

### Why Chunk Overlap?

Overlap prevents important information from being lost at chunk boundaries.

### Why Embeddings?

Embeddings convert text into numerical vector representations that capture semantic meaning.

### Why ChromaDB?

ChromaDB provides persistence, metadata storage, and efficient vector similarity search.

### How Retrieval Works?

The user query is embedded and compared against stored document embeddings to retrieve the most relevant chunks.

### How RAG Reduces Hallucinations?

The model answers using retrieved document context rather than relying solely on pretrained knowledge.

---

## Author

Mallikarjun Sonna

AI Engineering Internship Assignment

Built using LangChain, OpenAI, ChromaDB, and Streamlit.
