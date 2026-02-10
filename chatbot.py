# chatbot.py
# Orchestrates retrieval + generation + short-term memory safely

from retriever import retrieve_top_k_with_threshold
from generator import Generator
from safe_responses import NO_MATCH_RESPONSE
from memory import ConversationMemory

generator = Generator()
memory = ConversationMemory(max_turns=3)


def chat(user_query):
    # Add user message to memory
    memory.add_user_message(user_query)

    # Build context-aware query
    contextual_query = user_query

    results = retrieve_top_k_with_threshold(contextual_query)

    if results is None:
        return NO_MATCH_RESPONSE

    retrieved_chunks = [chunk for _, chunk in results]

    return generator.generate_answer(contextual_query, retrieved_chunks)
