import numpy as np
from embed import embed_text

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def get_best_tags(description, tag_list, top_k=5):
    desc_emb = embed_text(description)
    scores = []

    for tag in tag_list:
        tag_emb = embed_text(tag)
        score = cosine_similarity(desc_emb, tag_emb)
        scores.append((tag, score))

    # Sort by similarity
    scores.sort(key=lambda x: x[1], reverse=True)

    # Return top_k
    return scores[:top_k]
