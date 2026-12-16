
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


## Performance Benchmarking

The retrieval pipeline was benchmarked locally using
the research paper "Grasper: A High Performance
Distributed System for OLAP on Property Graphs."

### Experimental Setup

- Hardware: Apple MacBook Air
- Document length: 14 PDF pages
- Indexed document chunks: 122
- Embedding dimensionality: 384
- Evaluation queries: 5
- Hybrid retrieval candidates: 10
- Final reranked passages: 5

### Measured Results

| Metric | Result |
|---|---:|
| Document chunks | 122 |
| Embedding dimensions | 384 |
| Average semantic retrieval latency | 351 ms |
| Average hybrid retrieval latency | 6 ms |
| Average cross-encoder reranking latency | 633 ms |
| Combined hybrid retrieval and reranking | 639 ms |

### Performance Analysis

- Hybrid retrieval averaged 6 ms in this benchmark.
- The cross-encoder reranking stage represents
  the largest measured retrieval overhead.
- Persistent vector indexes avoid repeated
  document embedding computation.
- Conditional query rewriting reduces unnecessary
  LLM requests.
- Token streaming improves perceived responsiveness.

### Reproducibility

Run the benchmark using:

```bash
python benchmark_rag.py
```

Provide the path to a locally available research PDF.

### Benchmark Limitations

Results represent a small-scale local benchmark
using five queries on one research document.

Model initialization, caching, and execution order
may influence the measured latency.

These results exclude LLM generation, network
latency, and conversational query rewriting.

Retrieval accuracy metrics, including Precision@K,
Recall@K, MRR, and nDCG, require further evaluation
using annotated relevance judgments.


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


## Mathematical Foundations & Retrieval Algorithms

ScholarFlow combines dense semantic retrieval, sparse
lexical retrieval, rank fusion, neural reranking, and
context-conditioned language generation.

### 1. Document Chunking

Research documents are divided into overlapping chunks
to preserve contextual continuity.

$$
S=L-O
$$

$$
N=\max\left(1,\left\lceil
\frac{T-L}{L-O}
\right\rceil+1\right)
$$

Where:

- $T$ = document length
- $L$ = chunk size
- $O$ = overlap size
- $S$ = sliding window stride
- $N$ = number of chunks under fixed-window chunking

### 2. Dense Semantic Embeddings

Sentence Transformers encode document chunks and user
queries into a shared vector space.

$$
\mathbf{e}_i=f_\theta(c_i)
\in\mathbb{R}^{384}
$$

$$
\mathbf{e}_q=f_\theta(q)
$$

The resulting embedding vectors capture contextual
and semantic relationships between research concepts.

### 3. Cosine Similarity

Semantic relevance can be measured using cosine
similarity between query and document embeddings.

$$
\operatorname{sim}(q,d)=
\frac{\mathbf{e}_q^\top\mathbf{e}_d}
{\|\mathbf{e}_q\|_2\|\mathbf{e}_d\|_2}
$$

For L2-normalized embeddings:

$$
\operatorname{sim}(q,d)=
\hat{\mathbf{e}}_q^\top\hat{\mathbf{e}}_d
$$

### 4. FAISS Vector Search

FAISS enables efficient nearest-neighbor retrieval
over document embeddings.

The inner-product retrieval objective is:

$$
D_k(q)=
\operatorname{TopK}_{d_i\in D}
\left(\mathbf{e}_q^\top\mathbf{e}_i\right)
$$

For normalized embeddings, inner-product ranking
is equivalent to cosine-similarity ranking.

### 5. BM25 Sparse Retrieval

BM25 complements semantic retrieval with lexical
matching and document-length normalization.

$$
\operatorname{BM25}(q,d)=
\sum_{t\in q}
\operatorname{IDF}(t)
\frac{f(t,d)(k_1+1)}
{f(t,d)+k_1
\left(1-b+b\frac{|d|}{\operatorname{avgdl}}\right)}
$$

A common inverse document frequency formulation is:

$$
\operatorname{IDF}(t)=
\log\left(
1+\frac{N-n_t+0.5}{n_t+0.5}
\right)
$$

Where:

- $f(t,d)$ = term frequency
- $N$ = number of indexed documents
- $n_t$ = documents containing term $t$
- $k_1$ = term-frequency saturation parameter
- $b$ = document-length normalization parameter
- $\operatorname{avgdl}$ = average document length

### 6. Reciprocal Rank Fusion

Dense and sparse retrieval rankings are combined
using Reciprocal Rank Fusion (RRF).

$$
\operatorname{RRF}(d)=
\sum_{r\in R}
\frac{1}{k+r(d)}
$$

For two retrieval systems:

$$
\operatorname{RRF}(d)=
\frac{1}{k+r_{\text{FAISS}}(d)}
+
\frac{1}{k+r_{\text{BM25}}(d)}
$$

Only rankings containing the document contribute
to its fusion score.

RRF combines rankings without requiring their
original relevance scores to share the same scale.

### 7. Cross-Encoder Reranking

A cross-encoder jointly processes each query and
candidate passage to estimate relevance.

$$
s_i=g_\phi(q,d_i)
$$

$$
D_{\text{final}}=
\operatorname{TopK}_{d_i\in D_{\text{candidate}}}
(s_i)
$$

This creates a multi-stage retrieval pipeline:

Dense Retrieval + Sparse Retrieval
→ Rank Fusion → Neural Reranking

### 8. Conversational Query Rewriting

Context-dependent questions are transformed into
standalone research queries.

$$
q'=f_{\text{LLM}}(q,H)
$$

Where $H$ represents recent conversation history.

Standalone questions can bypass rewriting to
reduce unnecessary LLM calls.

### 9. Retrieval-Augmented Generation

The final answer is conditioned on the user query,
retrieved research evidence, and conversation history.

$$
C=\{d_1,d_2,\ldots,d_k\}
$$

$$
P_\theta(y\mid q,C,H)=
\prod_{t=1}^{T}
P_\theta(y_t\mid y_{<t},q,C,H)
$$

Where:

- $q$ = user query
- $C$ = retrieved research context
- $H$ = conversation history
- $y$ = generated answer
- $\theta$ = language model parameters

### 10. Structured Quiz Validation

A generated quiz is accepted only when its
structural constraints are satisfied.

$$
|Q|=10
$$

$$
\forall q_i\in Q,\quad
|\operatorname{Options}(q_i)|=4
$$

$$
a_i\in\{0,1,2,3\}
$$

$$
p_i\in P_{\text{retrieved}}
$$

Where $a_i$ is the correct answer index and
$p_i$ is the cited PDF page.

Invalid outputs are rejected and regenerated
using bounded retries.

Structural validation does not guarantee
factual correctness.

### 11. Learning Analytics

Individual quiz accuracy:

$$
A_i=\frac{c_i}{n_i}\times100
$$

Overall weighted accuracy:

$$
A_{\text{overall}}=
\frac{\sum_{i=1}^{m}c_i}
{\sum_{i=1}^{m}n_i}\times100
$$

Where $c_i$ is the number of correct answers
and $n_i$ is the number of questions.

### 12. Latency Benchmarking

End-to-end response latency can be decomposed as:

$$
T_{\text{total}}\approx
T_{\text{rewrite}}+
T_{\text{retrieve}}+
T_{\text{rerank}}+
T_{\text{generate}}+
T_{\text{overhead}}
$$

Average retrieval latency:

$$
\bar{T}=\frac{1}{N}\sum_{i=1}^{N}T_i
$$

Time to first token:

$$
TTFT=t_{\text{first token}}-t_{\text{request}}
$$

Token generation throughput:

$$
TPS=\frac{N_{\text{generated tokens}}}
{T_{\text{generation}}}
$$

### 13. Retrieval Evaluation Metrics

The following metrics define the planned
retrieval-quality evaluation framework.

**Precision@K**

$$
P@K=
\frac{|\text{Relevant}\cap\text{Retrieved}_K|}{K}
$$

**Recall@K**

$$
R@K=
\frac{|\text{Relevant}\cap\text{Retrieved}_K|}
{|\text{Relevant}|}
$$

**Mean Reciprocal Rank (MRR)**

$$
MRR=\frac{1}{N}
\sum_{i=1}^{N}\frac{1}{r_i}
$$

Queries with no relevant retrieved result
contribute zero to MRR.

**Normalized Discounted Cumulative Gain**

$$
DCG@K=
\sum_{i=1}^{K}
\frac{2^{rel_i}-1}{\log_2(i+1)}
$$

$$
nDCG@K=\frac{DCG@K}{IDCG@K}
$$

These metrics require annotated relevance judgments.
Retrieval accuracy results are pending evaluation.

## End-to-End Technical Implementation

### 1. Research Discovery and Ingestion

The React frontend communicates with the FastAPI
backend through REST APIs. Research agents discover
academic papers and retrieve available PDFs.

Users can also upload research documents directly.

### 2. Document Processing and Indexing

- Extract text and preserve PDF page metadata.
- Divide documents into overlapping chunks.
- Generate dense embeddings using Sentence Transformers.
- Store embeddings in persistent FAISS indexes.
- Build a BM25 index for lexical retrieval.

### 3. Hybrid Retrieval Pipeline

- Rewrite context-dependent conversational queries.
- Perform dense semantic and sparse lexical retrieval.
- Combine candidate rankings using Reciprocal Rank Fusion.
- Apply cross-encoder reranking.
- Select relevant passages for LLM generation.

### 4. Evidence-Conditioned Generation

GPT-4.1-mini receives retrieved research passages,
conversation history, and the student's question.

Responses include technical explanations, mathematical
notation, practical examples, and PDF page citations.

### 5. Real-Time Communication

FastAPI StreamingResponse delivers generated text
incrementally over HTTP.

The React frontend consumes the response using
ReadableStream and TextDecoder, progressively
rendering the mentor's explanation.

### 6. Structured Output Validation

Quiz responses are validated before being displayed.

The validation pipeline checks:

- Exactly 10 questions
- Four options per question
- Valid correct-answer indices
- Duplicate questions
- Answer explanations
- Retrieved PDF page references

Invalid responses trigger bounded regeneration attempts.

### 7. Persistent Learning State

SQLite stores research paper metadata, learning
sessions, conversation history, and quiz results.

Saved PDFs and FAISS indexes enable users to resume
previous research sessions without repeating ingestion.

### 8. Learning Analytics

The dashboard aggregates saved quiz attempts,
calculates weighted accuracy, and visualizes
historical learning performance.

## Engineering Optimizations

| Optimization | Purpose |
|---|---|
| Persistent FAISS indexes | Avoid repeated embedding computation |
| Hybrid retrieval | Combine semantic and lexical relevance |
| Cross-encoder reranking | Refine candidate ranking |
| Conditional query rewriting | Reduce unnecessary LLM calls |
| Bounded conversation history | Control context size |
| Token streaming | Improve perceived responsiveness |
| Structured validation | Prevent malformed quiz outputs |
| Bounded retries | Handle invalid LLM responses |
| Latency instrumentation | Measure pipeline performance |
