import pymupdf


def chunk_pdf(file_path, chunk_size=150, overlap=30):

    chunks = []

    with pymupdf.open(file_path) as document:

        for page_number, page in enumerate(document, start=1):

            text = page.get_text()
            words = text.split()

            step = chunk_size - overlap

            for start in range(0, len(words), step):

                chunk = " ".join(
                    words[start:start + chunk_size]
                )

                chunks.append({
                    "text": chunk,
                    "page": page_number,
                    "chunk_id": len(chunks)
                })

                if start + chunk_size >= len(words):
                    break

    return chunks