import time
from rag.vector_store import load_or_create_index
from rag.retriever import retrieve_chunks
from rag.hybrid import HybridRetriever
from rag.reranker import rerank_chunks

file_path = input("Enter PDF path: ").strip()

start = time.perf_counter()

index, chunks = load_or_create_index(file_path)

print("Index loading time:", round(
    time.perf_counter() - start, 3
), "seconds")

hybrid = HybridRetriever(chunks, index)

questions = [
    "What is the Expert Model?",
    "How does Grasper use RDMA?",
    "How does adaptive parallelism work?",
    "What are the limitations of existing systems?",
    "What are the main contributions?"
]

totals = [0, 0, 0]

for question in questions:

    print("\nQuestion:", question)

    start = time.perf_counter()

    semantic = retrieve_chunks(
        question, chunks, index, top_k=5
    )

    semantic_time = time.perf_counter() - start

    start = time.perf_counter()

    candidates = hybrid.search(question, top_k=10)

    hybrid_time = time.perf_counter() - start

    start = time.perf_counter()

    ranked = rerank_chunks(question, candidates, top_k=5)

    rerank_time = time.perf_counter() - start

    totals[0] += semantic_time
    totals[1] += hybrid_time
    totals[2] += rerank_time

    print("Semantic search:", round(semantic_time, 3))
    print("Hybrid search:", round(hybrid_time, 3))
    print("Reranking:", round(rerank_time, 3))

    print("Retrieved pages:",
          [r["page"] for r in ranked])

print("\n===== BENCHMARK RESULTS =====")

print("Total chunks:", len(chunks))
print("Vector dimensions:", index.d)

print("Average semantic latency:",
      round(totals[0] / len(questions), 3))

print("Average hybrid latency:",
      round(totals[1] / len(questions), 3))

print("Average reranking latency:",
      round(totals[2] / len(questions), 3))