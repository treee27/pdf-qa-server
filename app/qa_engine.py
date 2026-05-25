from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import re

MODEL_NAME = "google/flan-t5-base"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)


def extract_relevant_context(question, context):

    # Split into smaller logical chunks
    chunks = re.split(r'\n(?=[A-Z])', context)

    question_words = question.lower().split()

    scored = []

    for chunk in chunks:

        score = 0

        chunk_lower = chunk.lower()

        for word in question_words:
            if word in chunk_lower:
                score += 1

        scored.append((score, chunk))

    scored.sort(key=lambda x: x[0], reverse=True)

    top_chunks = [chunk for score, chunk in scored[:5]]

    return "\n".join(top_chunks)


def answer_question(question: str, context: str):

    relevant_context = extract_relevant_context(question, context)

    prompt = f"""
You are an AI assistant.

Answer the question ONLY from the provided context.

Provide a complete answer in 2-3 sentences.

Context:
{relevant_context}

Question:
{question}

Answer:
"""

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=1024
    )

    outputs = model.generate(
        **inputs,
        max_new_tokens=120,
        num_beams=5,
        early_stopping=True
    )

    answer = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return answer.strip()