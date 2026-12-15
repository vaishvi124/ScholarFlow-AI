import faiss
import numpy as np
import json
import hashlib
from pathlib import Path

from rag.chunker import chunk_pdf
from rag.embeddings import generate_embeddings


DB_FOLDER = Path("vector_db")
DB_FOLDER.mkdir(exist_ok=True)


def get_paper_id(file_path):

    content = Path(file_path).read_bytes()

    return hashlib.sha256(content).hexdigest()


def load_or_create_index(file_path):

    paper_id = get_paper_id(file_path)

    index_path = DB_FOLDER / f"{paper_id}.index"
    chunks_path = DB_FOLDER / f"{paper_id}.json"

    if index_path.exists() and chunks_path.exists():

        print("Loading existing vector index...")

        index = faiss.read_index(str(index_path))

        chunks = json.loads(
            chunks_path.read_text(encoding="utf-8")
        )

        return index, chunks

    print("Creating new vector index...")

    chunks = chunk_pdf(file_path)

    if not chunks:
        raise ValueError("No readable text found.")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = generate_embeddings(texts)

    embeddings = np.asarray(
        embeddings, dtype="float32"
    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    faiss.write_index(index, str(index_path))

    chunks_path.write_text(
        json.dumps(chunks, ensure_ascii=False),
        encoding="utf-8"
    )

    print("Vector index saved successfully.")

    return index, chunks