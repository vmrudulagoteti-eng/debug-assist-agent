from sentence_transformers import SentenceTransformer
import numpy as np
from app.config import HF_MODEL_NAME, LOG

LOG.info("Loading embedding model: %s ...", HF_MODEL_NAME)
hf_model = SentenceTransformer(HF_MODEL_NAME)
EMBED_DIM = hf_model.get_sentence_embedding_dimension()
LOG.info("Embedding dimension: %d", EMBED_DIM)

def get_local_embedding(text: str) -> np.ndarray:
    vec = hf_model.encode(text, normalize_embeddings=True)
    return vec.astype("float32")
