import lancedb
import os
from embeddings import create_embedding

DB_PATH = "./lancedb"

db = lancedb.connect(DB_PATH)
table = db.open_table("company_docs")

def get_embedding(text):
    return create_embedding(text)

def retrieve(query, k=5):
    query_embedding = get_embedding(query)

    results = (
        table.search(query_embedding)
        .limit(k)
        .to_pandas()
    )

    return results["text"].tolist()