import os
from typing import List
from openai import OpenAI
from app.core.logging import setup_logging

logger = setup_logging()

api_key = os.getenv('OPEN_AI_KEY')

client = OpenAI(api_key=api_key)


def tokenize_text(text: str) -> List[str]:
    """
    Dummy tokenizer (split by space).
    You can later swap with HuggingFace or custom tokenizers.
    """
    return text.split()


def get_embedding(text: str, model: str = 'text-embedding-3-small') -> List[float]:
    """
    Get embedding for given text using OpenAI embedding model.
    """
    try:
        response = client.embeddings.create(
            input=text,
            model=model
        )
        return response.data[0].embedding
    except Exception:
        logger.exception('Failed to generate embedding for provided text')
        raise
