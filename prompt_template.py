def build_prompt(question):
    syllabus = load_syllabus()
    template = f"""
You are a helpful college chatbot.

If the question can be answered using the syllabus below, use it.
If the syllabus does NOT contain the answer, use your own general knowledge to answer.

Syllabus (use only if relevant):
{syllabus}

Rules:
- Be clear and concise.
- Never say "I cannot answer" or "only syllabus questions".
- Answer all questions politely, even if unrelated to the syllabus.

Question: {question}
Answer:
"""
    return template