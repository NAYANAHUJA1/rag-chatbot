# test_memory.py
# Test short-term memory behavior

from chatbot import chat

conversation = [
    "I placed an order yesterday",
    "How can I track it?",
    "When will it arrive?",
    "What about refund time?"
]

for msg in conversation:
    print("\nUser:", msg)
    response = chat(msg)
    print("Bot:", response)
    print("-" * 50)
