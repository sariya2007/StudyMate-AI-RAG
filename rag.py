from pathlib import Path
import os
import json
import numpy as np
import fitz

from sentence_transformers import SentenceTransformer
from openai import OpenAI


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
STORE = ROOT / "store"

STORE.mkdir(exist_ok=True)

INDEX_FILE = STORE / "chunks.json"
VECTOR_FILE = STORE / "embeddings.npy"

MODEL_NAME = "all-MiniLM-L6-v2"


# ==========================================
# EMBEDDING MODEL
# ==========================================

_embedding_model = None


def get_embedding_model():

    global _embedding_model

    if _embedding_model is None:
        _embedding_model = SentenceTransformer(MODEL_NAME)

    return _embedding_model


# ==========================================
# PDF TEXT EXTRACTION
# ==========================================

def extract_pdf_chunks():

    if not DATA.exists():
        raise FileNotFoundError(
            f"PDF folder does not exist: {DATA}"
        )

    pdf_files = sorted(DATA.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            "No PDF files found inside the data folder."
        )

    chunks = []

    for pdf_file in pdf_files:

        document = fitz.open(pdf_file)

        try:

            for page_number, page in enumerate(document, start=1):

                text = page.get_text("text").strip()

                if not text:
                    continue

                chunk_size = 900
                overlap = 150
                start = 0

                while start < len(text):

                    content = text[start:start + chunk_size].strip()

                    if content:
                        chunks.append({
                            "file": pdf_file.name,
                            "page": int(page_number),
                            "text": content
                        })

                    start += chunk_size - overlap

        finally:
            document.close()

    if not chunks:
        raise ValueError(
            "PDF files were found, but no readable text was extracted."
        )

    return chunks


# ==========================================
# BUILD LOCAL SEARCH INDEX
# ==========================================

def load_index(force_rebuild=False):

    if (
        not force_rebuild
        and INDEX_FILE.exists()
        and VECTOR_FILE.exists()
    ):

        with open(INDEX_FILE, "r", encoding="utf-8") as file:
            chunks = json.load(file)

        vectors = np.load(VECTOR_FILE)

        if (
            len(chunks) > 0
            and len(chunks) == len(vectors)
        ):
            return chunks, vectors

    chunks = extract_pdf_chunks()

    model = get_embedding_model()

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    vectors = model.encode(
        texts,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    with open(INDEX_FILE, "w", encoding="utf-8") as file:
        json.dump(
            chunks,
            file,
            ensure_ascii=False,
            indent=2
        )

    np.save(VECTOR_FILE, vectors)

    return chunks, vectors


# ==========================================
# RETRIEVE RELEVANT PDF PASSAGES
# ==========================================

def retrieve(question, chunks, vectors, source_count=4):

    if not chunks or len(vectors) == 0:
        return []

    model = get_embedding_model()

    query_vector = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )[0]

    scores = np.dot(vectors, query_vector)

    count = min(int(source_count), len(chunks))

    best_indices = np.argsort(scores)[::-1][:count]

    results = []

    for index in best_indices:

        index = int(index)

        if 0 <= index < len(chunks):

            hit = dict(chunks[index])

            hit["score"] = float(scores[index])

            results.append(hit)

    return results


# ==========================================
# GEMINI AI ANSWER GENERATION
# ==========================================

def answer(question, hits, key):

    if not hits:
        return (
            "I could not find relevant information "
            "in your uploaded study chapters."
        )

    if not key or not key.strip():
        raise ValueError(
            "Gemini API key is missing. Please enter your API key."
        )

    context = "\n\n".join(
        (
            f"[{i}] File: {hit['file']}\n"
            f"Page: {hit['page']}\n"
            f"Content: {hit['text']}"
        )
        for i, hit in enumerate(hits, start=1)
    )

    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-flash-latest"
    ).strip()

    client = OpenAI(
        api_key=key.strip(),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        timeout=60.0,
        max_retries=1
    )

    try:

        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are StudyMate AI, an educational assistant. "
                        "Answer questions using the provided PDF context. "
                        "Explain concepts clearly and accurately. "
                        "Cite supporting passages using [1], [2], etc. "
                        "Never invent information that is not in the context. "
                        "If information is unavailable, say so. "
                        "Always reply in clear English."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"STUDY MATERIAL:\n{context}\n\n"
                        f"STUDENT QUESTION:\n{question}"
                    )
                }
            ],
            temperature=0.2
        )

        result = response.choices[0].message.content

        if not result:
            raise RuntimeError(
                "The AI returned an empty response."
            )

        return result.strip()

    except Exception as error:

        status = getattr(error, "status_code", "Unknown")

        details = getattr(error, "body", None)

        if details is None:
            details = str(error)

        raise RuntimeError(
            f"Gemini API request failed.\n"
            f"Model: {model_name}\n"
            f"Status: {status}\n"
            f"Details: {details}"
        ) from error