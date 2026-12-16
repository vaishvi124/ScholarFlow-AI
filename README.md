
# ScholarFlow AI

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?logo=react&logoColor=61DAFB)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4.1--mini-black)
![FAISS](https://img.shields.io/badge/Vector_Search-FAISS-blue)
![BM25](https://img.shields.io/badge/Retrieval-BM25-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)
![RAG](https://img.shields.io/badge/Architecture-Hybrid_RAG-purple)
![Vite](https://img.shields.io/badge/Vite-646CFF?logo=vite&logoColor=white)

## Application Demo

[![Watch Demo](https://img.shields.io/badge/Watch-Application_Demo-7C3AED?style=for-the-badge&logo=googledrive&logoColor=white)](https://drive.google.com/file/d/1U5ZsdJCD0X3ySr1MGku3ge1NhDCcf37O/view?usp=drive_link)

The demonstration showcases:

- Academic research discovery and PDF ingestion
- Hybrid Conversational RAG
- AI-powered research explanations
- Interactive quizzes and answer feedback
- Persistent research library
- Learning analytics dashboard

**An AI-powered research intelligence and personalized learning platform built using Hybrid Conversational Retrieval-Augmented Generation (RAG).**

ScholarFlow transforms academic research papers into interactive, context-aware learning experiences. It combines dense semantic retrieval, sparse lexical retrieval, neural reranking, conversational memory, and large language models to help users discover, understand, and critically analyze complex research literature.

The platform integrates research discovery, document ingestion, evidence-conditioned generation, interactive assessments, persistent learning sessions, and performance analytics into a unified full-stack application.

[Source Code](https://github.com/vaishvi124/ScholarFlow-AI) · [Architecture](#system-architecture) · [Mathematical Foundations](#mathematical-foundations) · [Benchmarks](#performance-benchmarking) · [Installation](#local-installation)

> **Project Status:** Functional local-development research platform. Public deployment, production authentication, and multi-user isolation are future improvements.

---

## Motivation

Academic research papers are often difficult to understand due to specialized terminology, mathematical complexity, unfamiliar methodologies, and fragmented explanations.

Traditional document summarization tools provide static summaries but offer limited support for contextual follow-up questions, source verification, interactive learning, and long-term knowledge retention.

ScholarFlow addresses these challenges by combining information retrieval and generative AI into a personalized research workspace that supports:

- Evidence-conditioned explanations rather than isolated LLM responses.
- Semantic and keyword-based retrieval across research documents.
- Conversational exploration of complex technical concepts.
- Page-level citations linked to the original PDF.
- Interactive assessments with structured output validation.
- Persistent learning sessions and progress tracking.

---

## Application Preview

### Research Discovery

Search academic literature by topic or upload an existing research paper to begin a personalized learning session.

![Research Discovery](screenshots/homepage.png)

### AI-Powered Research Mentor

A conversational research workspace with side-by-side PDF viewing, technical explanations, mathematical notation, and page-level citations.

![Research Mentor](screenshots/mentor.png)

### Interactive Learning and Assessment

Multiple-choice quizzes with answer feedback, explanations, scoring, and opportunities to discuss mistakes with the AI mentor.

![Interactive Quiz](screenshots/quiz.png)

### Persistent Research Library

Access previously studied research papers and resume saved learning sessions.

![Research Library](screenshots/library.png)

### Learning Analytics Dashboard

Track research activity, completed quizzes, historical scores, and overall learning accuracy.

![Learning Dashboard](screenshots/dashboard.png)

---

## System Architecture

ScholarFlow follows a modular full-stack architecture that separates the presentation layer, application services, retrieval pipeline, language model integration, and persistent storage.

```mermaid
flowchart TD
    U[User] --> UI[React and Vite Frontend]

    UI <-->|REST API and HTTP Streaming| API[FastAPI Backend]

    API --> DISC[Research Discovery Agents]
    API --> UP[PDF Upload]
    DISC --> DL[Open Access PDF Retrieval]

    UP --> PDF[PDF Extraction]
    DL --> PDF

    PDF --> CH[Overlapping Text Chunks]
    CH --> EMB[Sentence Transformer Embeddings]
    EMB --> FAISS[(FAISS Vector Index)]
    CH --> BM25[BM25 Keyword Index]

    API --> QUERY[Conversational Query Processing]
    QUERY --> REWRITE[Conditional Query Rewriting]

    REWRITE --> FAISS
    REWRITE --> BM25

    FAISS --> RRF[Reciprocal Rank Fusion]
    BM25 --> RRF

    RRF --> CE[Cross Encoder Reranking]
    CE --> CTX[Retrieved Evidence and Page Metadata]

    CTX --> LLM[OpenAI GPT-4.1-mini]

    LLM --> STREAM[Streaming Explanations]
    LLM --> VAL[Structured Quiz Validation]

    VAL -->|Invalid Output| RETRY[Bounded Regeneration]
    RETRY --> LLM

    VAL -->|Valid Output| QUIZ[Interactive Quiz]

    STREAM --> UI
    QUIZ --> UI

    API <--> DB[(SQLite Database)]
    API <--> FS[(Persistent PDF and Index Storage)]

    DB --> LIB[Research Library]
    DB --> DASH[Learning Analytics]

    LIB --> UI
    DASH --> UI
```

---

## Architecture Layers

| Layer | Responsibility | Technologies |
|---|---|---|
| Presentation | Research discovery, PDF viewing, chat, quizzes, analytics | React, Vite, JavaScript |
| API | Request handling, session management, orchestration | FastAPI, Uvicorn |
| Research services | Academic discovery, PDF retrieval, analysis and comparison | Python, Research APIs |
| Document processing | PDF extraction, chunking and page metadata | PyMuPDF |
| Dense retrieval | Semantic embedding generation and vector search | Sentence Transformers, FAISS |
| Sparse retrieval | Keyword relevance scoring | BM25 |
| Retrieval fusion | Combining semantic and lexical rankings | Reciprocal Rank Fusion |
| Neural reranking | Query-passage relevance estimation | Cross-Encoder |
| Generation | Conversational explanations and quiz generation | GPT-4.1-mini |
| Persistence | Research metadata, conversations and assessments | SQLite, File Storage |
| Rendering | Markdown and mathematical notation | React Markdown, KaTeX |

---

## End-to-End Technical Implementation

### 1. Research Discovery and Document Ingestion

The frontend communicates with FastAPI through HTTP REST endpoints.

Research papers can enter the system through two paths:

- Academic literature discovery and open-access PDF retrieval.
- Direct PDF upload by the user.

The backend extracts document text while preserving PDF page metadata for source attribution.

### 2. Document Chunking and Vector Indexing

Research documents are divided into smaller overlapping text chunks to preserve contextual continuity.

Each chunk is transformed into a 384-dimensional dense embedding using a Sentence Transformer.

Embeddings are indexed using FAISS for semantic retrieval. Persistent indexes allow previously processed papers to be reopened without recomputing all document embeddings.

A BM25 index provides complementary keyword-based retrieval.

### 3. Conversational Query Rewriting

Context-dependent questions are rewritten into standalone research queries using recent conversation history.

For example:

| Conversation | Content |
|---|---|
| Previous topic | Cross-encoder reranking |
| Follow-up question | How does it improve accuracy? |
| Rewritten query | How does cross-encoder reranking improve document retrieval relevance? |

Standalone questions can bypass rewriting through a lightweight heuristic, reducing unnecessary LLM calls.

### 4. Hybrid Information Retrieval

ScholarFlow combines two complementary retrieval approaches:

| Dense Retrieval | Sparse Retrieval |
|---|---|
| Semantic similarity | Exact keyword relevance |
| Sentence Transformer embeddings | BM25 term scoring |
| FAISS vector search | Lexical matching |
| Captures contextual relationships | Preserves technical terminology |

Reciprocal Rank Fusion combines the candidate rankings without requiring their original relevance scores to share the same scale.

### 5. Cross-Encoder Reranking

Retrieved candidates are jointly evaluated with the user query using a cross-encoder.

The reranker refines candidate ordering before the most relevant passages are passed to the language model.

The standard conversational pipeline retrieves 10 hybrid candidates and selects 5 reranked passages.

Quiz generation can use a broader retrieval context to cover more research concepts.

### 6. Evidence-Conditioned LLM Generation

GPT-4.1-mini receives:

- The research mentor system prompt.
- Retrieved research passages.
- PDF page metadata.
- Recent conversation history.
- The student's current question.

The mentor is instructed to distinguish retrieved evidence from illustrative examples, provide page citations, and acknowledge insufficient context.

Retrieved passages are treated as source data rather than executable instructions.

### 7. Streaming Communication

Normal mentor explanations are delivered incrementally using FastAPI's StreamingResponse.

The React frontend consumes the response using the browser's ReadableStream and TextDecoder interfaces.

```mermaid
sequenceDiagram
    participant U as User
    participant R as React Frontend
    participant F as FastAPI
    participant H as Hybrid RAG
    participant L as OpenAI
    participant D as SQLite

    U->>R: Ask research question
    R->>F: POST /mentor/stream
    F->>H: Process conversational query
    H->>H: Retrieve, fuse and rerank
    H->>L: Query + evidence + history

    loop Generated text chunks
        L-->>F: Stream text
        F-->>R: HTTP response chunk
        R-->>U: Progressive rendering
    end

    F->>D: Save completed conversation
```

Streaming improves perceived responsiveness by allowing the user to read the answer before generation finishes.

### 8. Structured Quiz Generation

Quiz requests follow a separate non-streaming generation path because the complete response must be validated before rendering.

The backend validates:

- Exactly 10 multiple-choice questions.
- Exactly four options per question.
- Correct-answer indices between 0 and 3.
- Non-empty question and explanation fields.
- Duplicate questions and options.
- PDF page references against retrieved pages.

Invalid outputs trigger bounded regeneration attempts.

```mermaid
flowchart TD
    A[Quiz Request] --> B[Hybrid Evidence Retrieval]
    B --> C[LLM Quiz Generation]
    C --> D[Parse JSON]
    D --> E{Structural Validation}

    E -->|Valid| F[Render Interactive Quiz]
    E -->|Invalid| G{Retries Remaining}

    G -->|Yes| H[Regenerate Response]
    H --> C
    G -->|No| I[Return Generation Error]

    F --> J[Answer Evaluation]
    J --> K[Quiz Score]
    K --> L[(SQLite)]
    L --> M[Learning Dashboard]
```

Structural validation ensures the accepted quiz format is compatible with the frontend. It does not independently guarantee factual correctness.

### 9. Persistent Learning State

SQLite stores research paper metadata, learning sessions, conversation history, and quiz results.

PDF files and vector indexes are maintained separately in local file storage.

This allows users to restore previously studied papers and continue their learning sessions.

### 10. Learning Analytics

The dashboard aggregates saved quiz attempts and research activity to provide:

- Number of studied papers.
- Number of learning sessions.
- Completed quiz attempts.
- Correct and incorrect answers.
- Overall weighted accuracy.
- Historical quiz performance.

---

## Mathematical Foundations

ScholarFlow combines linear algebra, information retrieval, neural relevance estimation, probabilistic language modeling, and structured output constraints.

The following equations describe the mathematical foundations of the retrieval architecture. Exact scoring variants and parameters depend on the underlying implementation.

### 1. Overlapping Document Chunking

For a fixed-window chunking scheme, the sliding window stride is:

$$
S=L-O
$$

The number of chunks can be expressed as:

$$
N=\max\left(1,
\left\lceil\frac{T-L}{L-O}\right\rceil+1
\right)
$$

Where:

- $T$ is the document length.
- $L$ is the chunk size.
- $O$ is the overlap size.
- $S$ is the stride.
- $N$ is the resulting number of chunks.

This formulation assumes fixed-size windows and $0\leq O<L$.

Overlapping chunks help preserve information across chunk boundaries.

### 2. Dense Semantic Embeddings

Each document chunk is encoded into a continuous vector representation:

$$
\mathbf{e}_i=f_\theta(c_i)
\in\mathbb{R}^{384}
$$

The query is encoded into the same vector space:

$$
\mathbf{e}_q=f_\theta(q)
$$

Where:

- $c_i$ is a document chunk.
- $q$ is the user query.
- $f_\theta$ is the embedding model.
- $\mathbf{e}_i$ is the document embedding.
- $\mathbf{e}_q$ is the query embedding.

The 384-dimensional embedding space was confirmed during local benchmarking.

### 3. Vector Similarity

Cosine similarity measures the angular relationship between two embedding vectors:

$$
\operatorname{sim}(q,d)=
\frac{\mathbf{e}_q^\top\mathbf{e}_d}
{\|\mathbf{e}_q\|_2\|\mathbf{e}_d\|_2}
$$

L2 normalization is defined as:

$$
\hat{\mathbf{e}}=
\frac{\mathbf{e}}{\|\mathbf{e}\|_2}
$$

For normalized vectors, cosine similarity is equivalent to their inner product:

$$
\operatorname{sim}(q,d)=
\hat{\mathbf{e}}_q^\top\hat{\mathbf{e}}_d
$$

Squared Euclidean distance provides another vector retrieval objective:

$$
d_{L2}(q,d)=
\|\mathbf{e}_q-\mathbf{e}_d\|_2^2
$$

For normalized vectors:

$$
\|\hat{\mathbf{e}}_q-\hat{\mathbf{e}}_d\|_2^2
=
2-2\hat{\mathbf{e}}_q^\top\hat{\mathbf{e}}_d
$$

Thus, normalized inner-product and squared-L2 rankings are equivalent.

### 4. FAISS Nearest-Neighbor Retrieval

The semantic retrieval objective is to select the most relevant document embeddings.

For a similarity-based formulation:

$$
D_k(q)=
\operatorname{TopK}_{d_i\in D}
\left(\operatorname{sim}(q,d_i)\right)
$$

Where $D$ is the indexed document collection and $k$ is the number of retrieved candidates.

FAISS supports efficient vector similarity and nearest-neighbor search.

### 5. BM25 Sparse Retrieval

BM25 estimates lexical relevance through term frequency, inverse document frequency, and document-length normalization.

$$
\operatorname{BM25}(q,d)=
\sum_{t\in q}
\operatorname{IDF}(t)
\frac{f(t,d)(k_1+1)}
{f(t,d)+k_1
\left(1-b+b\frac{|d|}{\operatorname{avgdl}}\right)}
$$

A common positive IDF formulation is:

$$
\operatorname{IDF}(t)=
\log\left(
1+\frac{N-n_t+0.5}{n_t+0.5}
\right)
$$

Where:

- $f(t,d)$ is the frequency of term $t$ in document $d$.
- $N$ is the number of indexed documents.
- $n_t$ is the number of documents containing term $t$.
- $k_1$ controls term-frequency saturation.
- $b$ controls document-length normalization.
- $\operatorname{avgdl}$ is the average document length.

The exact IDF formulation depends on the BM25 implementation.

### 6. Reciprocal Rank Fusion

Dense and sparse retrieval rankings are combined using Reciprocal Rank Fusion.

$$
\operatorname{RRF}(d)=
\sum_{r\in R_d}
\frac{1}{k+r(d)}
$$

For a document appearing in both retrieval rankings:

$$
\operatorname{RRF}(d)=
\frac{1}{k+r_{\text{FAISS}}(d)}
+
\frac{1}{k+r_{\text{BM25}}(d)}
$$

Where:

- $R_d$ contains rankings in which document $d$ appears.
- $r(d)$ is its rank position.
- $k$ is the rank smoothing constant.

RRF avoids direct comparison between heterogeneous semantic and lexical relevance scores.

### 7. Cross-Encoder Neural Reranking

A cross-encoder jointly evaluates the query and each candidate passage:

$$
s_i=g_\phi(q,d_i)
$$

Where $g_\phi$ is the neural reranking model.

The final evidence set is selected as:

$$
D_{\text{final}}=
\operatorname{TopK}_{d_i\in D_{\text{candidate}}}
(s_i)
$$

Unlike independent embedding comparison, joint query-document encoding enables finer-grained relevance estimation.

### 8. Conversational Query Rewriting

Context-dependent queries are transformed into standalone research questions:

$$
q'=f_{\text{LLM}}(q,H)
$$

Where:

- $q$ is the original question.
- $H$ is recent conversation history.
- $q'$ is the rewritten query.

Conditional rewriting can be represented as:

$$
q'=
\begin{cases}
f_{\text{LLM}}(q,H), & \text{context-dependent query}\\
q, & \text{standalone query}
\end{cases}
$$

This reduces unnecessary model calls for sufficiently self-contained questions.

### 9. Retrieval-Augmented Generation

The retrieved evidence context is represented as:

$$
C=\{d_1,d_2,\ldots,d_k\}
$$

The language model generates an answer conditioned on the query, evidence, and conversation history:

$$
P_\theta(y\mid q,C,H)=
\prod_{t=1}^{T}
P_\theta(y_t\mid y_{<t},q,C,H)
$$

Where:

- $q$ is the user query.
- $C$ is retrieved evidence.
- $H$ is conversation history.
- $y_t$ is the generated token at position $t$.
- $\theta$ represents language model parameters.

Retrieval augments the model's input with document-specific information rather than relying exclusively on parametric knowledge.

### 10. Structured Output Constraints

An accepted quiz must satisfy the following constraints:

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

Where:

- $Q$ is the generated quiz.
- $a_i$ is the correct-answer index.
- $p_i$ is the cited PDF page.
- $P_{\text{retrieved}}$ is the set of retrieved PDF pages.

These constraints are enforced programmatically through backend validation and bounded retries.

### 11. Learning Analytics

Individual quiz accuracy is calculated as:

$$
A_i=\frac{c_i}{n_i}\times100
$$

Overall weighted accuracy across multiple attempts is:

$$
A_{\text{overall}}=
\frac{\sum_{i=1}^{m}c_i}
{\sum_{i=1}^{m}n_i}
\times100
$$

Where $c_i$ is the number of correct answers and $n_i$ is the total number of questions in attempt $i$.

### 12. Latency and Throughput

End-to-end response latency can be decomposed into:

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
\bar{T}=\frac{1}{N}
\sum_{i=1}^{N}T_i
$$

Time to first token:

$$
TTFT=t_{\text{first token}}-t_{\text{request}}
$$

Token generation throughput:

$$
TPS=
\frac{N_{\text{generated tokens}}}
{T_{\text{generation}}}
$$

---

## Performance Benchmarking

The retrieval pipeline was benchmarked locally using:

**Grasper: A High Performance Distributed System for OLAP on Property Graphs**

### Experimental Setup

| Parameter | Configuration |
|---|---|
| Hardware | Apple MacBook Air |
| Document length | 14 PDF pages |
| Indexed document chunks | 122 |
| Embedding dimensions | 384 |
| Evaluation queries | 5 |
| Hybrid retrieval candidates | 10 |
| Final reranked passages | 5 |

### Measured Results

| Metric | Average Latency |
|---|---:|
| Semantic retrieval | 351 ms |
| Hybrid retrieval | 6 ms |
| Cross-encoder reranking | 633 ms |
| Hybrid retrieval + reranking | 639 ms |

```mermaid
xychart-beta
    title "Measured Retrieval Latency (ms)"
    x-axis ["Semantic", "Hybrid", "Reranking"]
    y-axis "Milliseconds" 0 --> 700
    bar [351, 6, 633]
```

### Performance Observations

- The system indexed 122 document chunks using 384-dimensional embeddings.
- Hybrid retrieval averaged 6 ms in the observed benchmark.
- Hybrid retrieval and cross-encoder reranking together averaged approximately 639 ms.
- Cross-encoder reranking represented the largest measured retrieval-stage overhead.
- Persistent vector indexes eliminate unnecessary repeated document embedding computation when existing indexes are reused.

### Reproducibility

Run:

```bash
python benchmark_rag.py
```

Provide the local path to the Grasper research PDF when prompted.

### Benchmark Limitations

These measurements represent a small-scale local experiment involving one research document and five queries.

Model initialization, caching, hardware, and execution order may influence the measured latency.

The benchmark does not include LLM generation, network latency, or conversational query rewriting.

The semantic and hybrid timings should not be interpreted as a controlled speedup comparison without additional warm-up runs and repeated experiments.

---

## Retrieval Quality Evaluation

The following metrics define the planned retrieval-quality evaluation framework.

### Precision@K

$$
P@K=
\frac{|R\cap D_K|}{K}
$$

### Recall@K

$$
R@K=
\frac{|R\cap D_K|}{|R|}
$$

Where $R$ represents the relevant document set and $D_K$ represents the top-K retrieved documents.

### Mean Reciprocal Rank

$$
MRR=
\frac{1}{N}
\sum_{i=1}^{N}\frac{1}{r_i}
$$

Where $r_i$ is the rank of the first relevant result for query $i$.

Queries with no relevant retrieved result contribute zero.

### Normalized Discounted Cumulative Gain

$$
DCG@K=
\sum_{i=1}^{K}
\frac{2^{rel_i}-1}{\log_2(i+1)}
$$

$$
nDCG@K=
\frac{DCG@K}{IDCG@K}
$$

These metrics require annotated relevance judgments. Retrieval accuracy results are pending evaluation and are not inferred from latency measurements.

---

## Engineering Decisions and Optimizations

| Engineering Decision | Technical Benefit |
|---|---|
| Hybrid dense and sparse retrieval | Combines semantic relationships with exact terminology |
| Reciprocal Rank Fusion | Combines heterogeneous retrieval rankings |
| Cross-encoder reranking | Refines candidate relevance before generation |
| Overlapping document chunks | Preserves contextual continuity |
| Persistent FAISS indexes | Avoids repeated document embedding computation |
| Conditional query rewriting | Reduces unnecessary LLM requests |
| Bounded conversation history | Controls conversational context size |
| Token streaming | Improves perceived response latency |
| Structured quiz validation | Prevents malformed quiz data from reaching the frontend |
| Bounded regeneration | Handles invalid LLM outputs without unlimited retries |
| Page-level source attribution | Improves research evidence traceability |
| SQLite persistence | Restores previous research sessions |
| Latency instrumentation | Supports retrieval and generation benchmarking |
| Modular architecture | Separates retrieval, generation, API and presentation logic |

---

## API Connectivity

The React frontend communicates with the FastAPI backend using JSON-based HTTP requests, multipart PDF uploads, and incremental HTTP response streaming.

### Research APIs

| Method | Endpoint | Responsibility |
|---|---|---|
| GET | `/search` | Academic paper discovery |
| POST | `/analyze` | Research paper analysis |
| POST | `/compare` | Research paper comparison |

### Mentor APIs

| Method | Endpoint | Responsibility |
|---|---|---|
| POST | `/mentor/upload` | Upload and process research PDF |
| POST | `/mentor/paper` | Start learning a discovered paper |
| POST | `/mentor/chat` | Generate conversational response or quiz |
| POST | `/mentor/stream` | Stream mentor explanations |

### Persistence and Analytics APIs

| Method | Endpoint | Responsibility |
|---|---|---|
| GET | `/library` | Retrieve saved research papers |
| GET | `/library/resume/{session_id}` | Restore previous learning session |
| GET | `/library/pdf/{session_id}` | Retrieve saved PDF |
| POST | `/quiz/save` | Persist completed quiz results |
| GET | `/quiz/history/{session_id}` | Retrieve quiz history |
| GET | `/dashboard` | Aggregate learning analytics |

### Example Mentor Request

```json
{
  "session_id": "example-session-id",
  "message": "Explain the methodology and main contributions."
}
```

The backend retrieves relevant document passages, generates a context-conditioned response, and returns the result to the frontend.

Interactive API documentation is available through FastAPI Swagger UI when the backend is running locally.

---

## Technology Stack

### Frontend

- React
- Vite
- JavaScript
- CSS
- React Markdown
- KaTeX
- Browser Fetch API
- ReadableStream

### Backend

- Python
- FastAPI
- Uvicorn
- Pydantic
- PyMuPDF

### Artificial Intelligence and Information Retrieval

- OpenAI GPT-4.1-mini
- Sentence Transformers
- FAISS
- BM25
- Reciprocal Rank Fusion
- Cross-Encoder Reranking
- Conversational Query Rewriting
- Retrieval-Augmented Generation
- Structured Output Validation

### Data and Persistence

- SQLite
- Persistent Vector Indexes
- Local PDF Storage
- Conversation History
- Quiz Analytics

### Development Tools

- Git
- GitHub
- VS Code
- npm
- Python Virtual Environments

---

## Local Installation

### Prerequisites

- Python compatible with the project dependencies.
- Node.js and npm.
- An OpenAI API key.
- Git.

The application was developed and tested locally on macOS.

### 1. Clone the Repository

```bash
git clone https://github.com/vaishvi124/ScholarFlow-AI.git
cd ScholarFlow-AI
```

### 2. Create a Python Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key
```

Additional research API credentials may be required depending on the discovery service being used.

Never commit real API keys to the repository.

OpenAI API requests may incur usage charges.

### 5. Initialize the Database

```bash
python -m database.db
```

### 6. Start the FastAPI Backend

```bash
uvicorn backend.main:app
```

### 7. Start the React Frontend

Open a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

### 8. Access the Application

| Service | Local URL |
|---|---|
| ScholarFlow Website | http://localhost:5173 |
| FastAPI Backend | http://127.0.0.1:8000 |
| Interactive API Documentation | http://127.0.0.1:8000/docs |

Both frontend and backend servers must remain running.

These are local development addresses, not publicly deployed website links.

---

## Limitations

- Currently designed for local, single-user operation.
- Public deployment and production authentication are pending.
- LLM-generated explanations require independent factual verification.
- Valid PDF page references do not guarantee that every generated claim is supported by the cited passage.
- Research PDF availability depends on accessible document sources.
- Local embedding and reranking models require computational resources.
- Retrieval-quality evaluation requires annotated relevance datasets.
- The current performance benchmark is limited to one document and five queries.

---

## Future Improvements

- Annotated retrieval evaluation datasets.
- Precision, Recall, MRR, and nDCG benchmarking.
- Automated citation-entailment verification.
- Automated unit and integration testing.
- GitHub Actions continuous integration.
- Multi-user authentication and data isolation.
- API rate limiting and secure document ingestion.
- Docker containerization.
- Secure cloud deployment.

---

## Author

**Vaishvi Rakesh Shah**

M.S. Computer Science  
University of Southern California

Interests: Artificial Intelligence, Machine Learning, Information Retrieval, Large Language Models, and Full-Stack Software Engineering.

[GitHub Profile](https://github.com/vaishvi124)

---

ScholarFlow AI explores the intersection of information retrieval, generative AI, and personalized research learning through a modular, evidence-conditioned full-stack architecture.
