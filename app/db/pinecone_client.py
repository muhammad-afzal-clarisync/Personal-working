import os
from pinecone import Pinecone
from app.core.logging import setup_logging

logger = setup_logging()

  
def get_pinecone_index(index_name: str):
    api_key = os.getenv("PINECONE_API_KEY")
    logger.info(f"PINECE_API_KEY={api_key}")
    pc = Pinecone(api_key=api_key)
    return pc.Index(index_name)
