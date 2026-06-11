from functools import lru_cache

import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def _load_model() -> SentenceTransformer:
    """Load the embedding model once and reuse it for all requests."""
    return SentenceTransformer(MODEL_NAME)


def get_embedding(text: str) -> np.ndarray:
    """Generate a normalized embedding vector for the provided text."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("text must be a non-empty string")

    model = _load_model()
    embedding = model.encode(
        text,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )

    return np.asarray(embedding, dtype=np.float32)
