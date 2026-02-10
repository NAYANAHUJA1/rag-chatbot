# test_threshold.py
# Test similarity threshold behavior

from retriever import retrieve_top_k_with_threshold
from safe_responses import NO_MATCH_RESPONSE

queries = [
    "How can I track my order?",
    "Tell me about refund time",
    "Give me special discount exception",   # out-of-scope
    "asdfghjkl"                              # nonsense input
]

for query in queries:
    print("\nUser Query:", query)

    results = retrieve_top_k_with_threshold(query)

    if results is None:
        print("BOT RESPONSE:", NO_MATCH_RESPONSE)
    else:
        for score, chunk in results:
            print("Similarity:", round(score, 3))
            print("Chunk ID:", chunk["chunk_id"])
            print("Text:", chunk["text"])
            print("-" * 30)
