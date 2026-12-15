
# ScholarFlow AI

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4.1--mini-black)
![FAISS](https://img.shields.io/badge/Vector_Search-FAISS-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)
![RAG](https://img.shields.io/badge/AI-Hybrid_RAG-purple)

An AI-powered research intelligence and personalized learning platform that transforms academic papers into interactive, context-aware learning experiences.

ScholarFlow combines hybrid retrieval, semantic embeddings, cross-encoder reranking, conversational memory, and large language models to help users discover, understand, and study complex research papers.

> **Status:** Local development. Production authentication and deployment are pending.

## How It Works

```mermaid
flowchart TD
    A[React Research Workspace] --> B[FastAPI Backend]
    B --> C[Academic Paper Discovery]
    B --> D[PDF Upload]
    C --> E[Open Access PDF Retrieval]
    D --> F[PDF Extraction and Chunking]
    E --> F
    F --> G[Sentence Transformer Embeddings]
    G --> H[(FAISS Vector Index)]
    F --> I[BM25 Keyword Index]
    B --> J[Conversational Query Rewriting]
    J --> H
    J --> I
    H --> K[Reciprocal Rank Fusion]
    I --> K
    K --> L[Cross Encoder Reranking]
    L --> M[GPT-4.1-mini]
    M --> N[Streaming Explanations]
    M --> O[Structured Quiz Validation]
    N --> A
    O --> A
    B --> P[(SQLite Database)]
    P --> Q[Research Library and Analytics]
    Q --> A
```

## Core Features

### Research Discovery

- Search academic research papers by topic.
- Retrieve accessible research PDFs.
- Upload existing research documents.
- Explore research through an AI-powered mentor.

### Hybrid Conversational RAG

- Semantic retrieval using FAISS.
- Keyword retrieval using BM25.
- Reciprocal Rank Fusion.
- Cross-encoder reranking.
- Context-aware query rewriting.
- Persistent vector indexes.
- Page-level research citations.
- Streaming LLM responses.

### Interactive Learning

- Personalized research explanations.
- Mathematical equation rendering.
- Side-by-side PDF viewing.
- Interactive multiple-choice quizzes.
- Backend quiz structure validation.
- Answer explanations and performance feedback.

### Research Library

- Persistent research paper storage.
- Saved conversation history.
- Resume previous learning sessions.
- Quiz result storage.
- Learning analytics dashboard.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, Vite, JavaScript, CSS |
| Backend | Python, FastAPI, Uvicorn |
| LLM | OpenAI GPT-4.1-mini |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| Keyword Search | BM25 |
| Retrieval Fusion | Reciprocal Rank Fusion |
| Reranking | Cross-Encoder |
| Database | SQLite |
| Rendering | React Markdown, KaTeX |

## Project Structure

```text
ScholarFlow/
├── agents/
│   ├── researcher.py
│   ├── analyzer.py
│   ├── comparator.py
│   ├── mentor.py
│   ├── planner.py
│   ├── verifier.py
│   └── writer.py
├── backend/
│   └── main.py
├── database/
│   ├── db.py
│   └── storage.py
├── frontend/
│   └── src/
│       ├── App.jsx
│       ├── Mentor.jsx
│       ├── Quiz.jsx
│       ├── Library.jsx
│       └── Dashboard.jsx
├── rag/
│   ├── chunker.py
│   ├── embeddings.py
│   ├── retriever.py
│   ├── vector_store.py
│   ├── hybrid.py
│   ├── reranker.py
│   ├── conversation.py
│   ├── generator.py
│   └── quiz_validator.py
├── tools/
├── prompts/
├── llm.py
├── orchestrator.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd ScholarFlow-AI
```

Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file and configure your API keys:

```env
OPENAI_API_KEY=your_api_key
```

Initialize the database:

```bash
python -m database.db
```

Start the backend:

```bash
uvicorn backend.main:app
```

Start the frontend in a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

Backend API: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /search | Discover research papers |
| POST | /mentor/upload | Upload a research PDF |
| POST | /mentor/paper | Learn a discovered paper |
| POST | /mentor/chat | Conversational learning |
| POST | /mentor/stream | Stream AI explanations |
| GET | /library | Retrieve saved papers |
| GET | /library/resume/{session_id} | Restore learning |
| POST | /quiz/save | Save quiz results |
| GET | /dashboard | Learning analytics |

## Performance Evaluation

The retrieval pipeline includes benchmarking support
for semantic search, hybrid retrieval, and reranking.

```bash
python benchmark_rag.py
```

Evaluation areas:

- Retrieval latency
- Vector indexing performance
- Time to first token
- LLM token consumption
- Structured output validation

Measured results will be added after benchmarking.

## Engineering Highlights

- Hybrid retrieval architecture combining dense
  and sparse information retrieval.
- Persistent vector indexing to avoid unnecessary
  embedding regeneration.
- Conversational query rewriting for contextual
  follow-up questions.
- Streaming generation for improved responsiveness.
- Structured LLM output validation with retries.
- Persistent learning sessions and analytics.

## Limitations

- Currently designed for local, single-user operation.
- PDF availability depends on open-access sources.
- Generated answers and citations require verification.
- Production authentication and rate limiting are pending.

## Future Improvements

- Retrieval accuracy evaluation
- Automated integration tests
- Docker containerization
- Continuous integration
- Secure cloud deployment
