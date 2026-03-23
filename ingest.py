import os
import lancedb
import pandas as pd
from pypdf import PdfReader
from embeddings import create_embedding
import docx
from loguru import logger

DB_PATH = "./lancedb"
DATA_PATH = "./data"


db = lancedb.connect(DB_PATH)

def get_embedding(text):
    return create_embedding(text)

def load_pdfs():
    docs = []
    for file in os.listdir(DATA_PATH):
        if file.endswith(".pdf"):
            reader = PdfReader(os.path.join(DATA_PATH, file))
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            docs.append((file, text))
    return docs

def read_docx(path):
    try:
        doc = docx.Document(path)
        return "\n".join(p.text for p in doc.paragraphs)
    except Exception as e:
        logger.error(f"Error reading DOCX file {path}: {e}")
        return ""

def chunk_text(text, size=500):
    return [text[i:i+size] for i in range(0, len(text), size)]


def load_documents():
    docs = []
    for file in os.listdir(DATA_PATH):
        if file.endswith(".pdf"):
            load_pdfs()
        elif file.endswith(".docx"):
            text = read_docx(os.path.join(DATA_PATH, file))
            docs.append((file, text))
    return docs

def ingest():
    rows = []

    docs = load_documents()
    for doc_id, text in docs:
        chunks = chunk_text(text)

        for i, chunk in enumerate(chunks):
            rows.append({
                "id": f"{doc_id}_{i}",
                "text": chunk,
                "embedding": get_embedding(chunk)
            })

    df = pd.DataFrame(rows)

    table = db.create_table("company_docs", data=df, mode="overwrite")
    logger.info("Data ingested into LanceDB")

if __name__ == "__main__":
    ingest()