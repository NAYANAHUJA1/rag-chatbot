# generate_embeddings.py
# This script generates embeddings for FAQ chunks (offline step)

from sentence_transformers import SentenceTransformer
from faq_data import faq_chunks

# Load the embedding model (locked in design phase)
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

print("Embedding model loaded.")

# Generate embeddings for each FAQ chunk
texts = [chunk["text"] for chunk in faq_chunks]
embeddings = model.encode(texts)

print("Total embeddings generated:", len(embeddings))
print("Embedding vector size:", len(embeddings[0]))
