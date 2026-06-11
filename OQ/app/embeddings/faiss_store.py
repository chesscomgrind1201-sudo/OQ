from pathlib import Path

import faiss
import numpy as np

FAISS_PATH = Path("data/faiss.index")
EMBEDDING_DIMENSION = 384


def create_index() -> faiss.IndexFlatIP:
    """Create a new FAISS index using inner-product similarity."""
    return faiss.IndexFlatIP(EMBEDDING_DIMENSION)


def save_index(index: faiss.IndexFlatIP, path: str = str(FAISS_PATH)) -> None:
    """Save the FAISS index to disk."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    faiss.write_index(index, path)


def load_index(path: str = str(FAISS_PATH)) -> faiss.IndexFlatIP:
    """Load a FAISS index from disk."""
    if not Path(path).exists():
        raise FileNotFoundError(f"FAISS index not found at: {path}")

    return faiss.read_index(path)


def add_embedding(index: faiss.IndexFlatIP, embedding: np.ndarray) -> None:
    """Add one pre-generated embedding vector to the FAISS index."""
    vector = np.asarray(embedding, dtype=np.float32).reshape(1, -1)
    index.add(vector)


def search(index: faiss.IndexFlatIP, embedding: np.ndarray, top_k: int = 5) -> tuple[np.ndarray, np.ndarray]:
    """Search for the most similar embeddings in the FAISS index."""
    query_vector = np.asarray(embedding, dtype=np.float32).reshape(1, -1)
    scores, indices = index.search(query_vector, min(top_k, index.ntotal))
    return scores, indices
