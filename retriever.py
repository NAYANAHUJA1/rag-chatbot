# retriever.py
# Retriever with similarity threshold and safe fallback

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from faq_data import faq_chunks
from safe_responses import NO_MATCH_RESPONSE

# Load embedding model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Prepare FAQ embeddings (offline-style, but kept in memory here)
faq_texts = [chunk["text"] for chunk in faq_chunks]
faq_embeddings = model.encode(faq_texts)

print("FAQ embeddings ready.")

# Similarity threshold (design decision)
SIMILARITY_THRESHOLD = 0.5


def retrieve_top_k_with_threshold(query, top_k=3):
    """
    Retrieve top-k FAQ chunks only if similarity passes threshold.
    Returns either:
    - List of (score, chunk) tuples
    - None if no chunk is confident enough
    """

    query_embedding = model.encode([query])
    similarities = cosine_similarity(query_embedding, faq_embeddings)[0]

    scored_chunks = list(zip(similarities, faq_chunks))
    scored_chunks.sort(key=lambda x: x[0], reverse=True)

    # Check highest similarity score
    best_score = scored_chunks[0][0]

    if best_score < SIMILARITY_THRESHOLD:
        return None

    return scored_chunks[:top_k]
