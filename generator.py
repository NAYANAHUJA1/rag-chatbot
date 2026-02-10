# generator.py
# Controlled text generation using retrieved context only

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


class Generator:
    def __init__(self):
        model_name = "google/flan-t5-small"
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    def generate_answer(self, user_query, retrieved_chunks):
        """
        Generate an answer using ONLY the retrieved chunks.
        """

        context_text = "\n".join(
            [chunk["text"] for chunk in retrieved_chunks]
        )

        prompt = (
            "You are a customer support assistant.\n"
            "Answer the user's question using ONLY the information below.\n"
            "If the answer is not present, say you do not have enough information.\n\n"
            f"Information:\n{context_text}\n\n"
            f"Question:\n{user_query}\n\n"
            "Answer:"
        )

        inputs = self.tokenizer(
            prompt,
            return_tensors="pt",
            truncation=True,
            max_length=512
        )

        outputs = self.model.generate(
            **inputs,
            max_new_tokens=100,
            temperature=0.0
        )

        answer = self.tokenizer.decode(
            outputs[0],
            skip_special_tokens=True
        )

        return answer.strip()
