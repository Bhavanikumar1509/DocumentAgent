import requests
import json
import os
from google import genai
from loguru import logger

google_api_key= os.environ["GOOGLE_API_KEY"]
embedding_model= os.environ.get("EMBEDDING_MODEL", "gemini-embedding-001")

def create_embedding(text):
    """Creating embedding using genai

    Args:
        text (_type_): _description_
    """
    logger.debug(f"creating embeddings for the document chunk")
    client= genai.Client(api_key=google_api_key)
    result = client.models.embed_content(
        model=embedding_model,
        contents=text
    )
    return result.embeddings[0].values
