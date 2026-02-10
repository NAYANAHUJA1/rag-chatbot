# faq_data.py
# This file contains the FAQ knowledge base as structured data.

faq_chunks = [
    {
        "chunk_id": 1,
        "section": "Orders & Shipping",
      "category": "Orders & Shipping",
        "intent_type": "information",
        "risk_level": "low",
        "requires_human": False,
        "text": (
            "Customers can track their order by logging into their account and "
            "visiting the 'My Orders' section. Tracking details are available once "
            "the order has been shipped."
        ),
    },
    {
        "chunk_id": 2,
        "section": "Orders & Shipping",
        "category": "Orders & Shipping",
        "intent_type": "information",
        "risk_level": "medium",
        "requires_human": False,
        "text": (
            "Delivery usually takes 3 to 7 business days depending on the customer's "
            "location. The estimated delivery time is shown while placing the order."
        ),
    },
    {
        "chunk_id": 3,
        "section": "Orders & Shipping",
        "category": "Orders & Shipping",
        "intent_type": "process",
        "risk_level": "medium",
        "requires_human": True,
        "text": (
            "Customers can change their delivery address only before the order is "
            "shipped. They should contact customer support as soon as possible to "
            "request the change."
        ),
    },
]
