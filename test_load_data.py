# test_load_data.py
# Simple test to verify that FAQ data loads correctly.

from faq_data import faq_chunks

print("Total FAQ chunks loaded:", len(faq_chunks))

for chunk in faq_chunks:
    print("\n---")
    print("Chunk ID:", chunk["chunk_id"])
    print("Category:", chunk["category"])
    print("Intent:", chunk["intent_type"])
    print("Requires Human:", chunk["requires_human"])
    print("Text:", chunk["text"])
