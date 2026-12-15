import pymupdf


def read_pdf(file_path):

    pages = []

    with pymupdf.open(file_path) as document:

        for page_number, page in enumerate(document, start=1):

            pages.append(
                f"\n--- PDF Page {page_number} ---\n"
                + page.get_text()
            )

    return "\n".join(pages)