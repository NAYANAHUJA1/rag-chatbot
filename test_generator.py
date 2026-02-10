# test_generator.py
# Test full RAG pipeline (retrieval + generation)

from chatbot import chat

queries = [
    "How can I track my order?",
    "When will I get my refund?",
    "Give me special discount exception",
    "asdfghjkl"
]

for query in queries:
    print("\nUser:", query)
    response = chat(query)
    print("Bot:", response)
    print("-" * 50)
