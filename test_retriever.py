# test_retriever.py
# Test the retriever logic

from retriever import retrieve_top_k

query = "How can I track my order?"

results = retrieve_top_k(query, top_k=3)

print("User Query:", query)
print("\nTop results:\n")

for score, chunk in results:
    print("Similarity Score:", round(score, 3))
    print("Chunk ID:", chunk["chunk_id"])
    print("Text:", chunk["text"])
    print("-" * 40)
