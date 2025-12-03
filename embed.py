from sentence_transformers import SentenceTransformer

# Load once and reuse (downloads small 90MB model)
_model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_text(text: str):
    """Return a vector embedding for input text."""
    return _model.encode([text], convert_to_numpy=True)[0]
