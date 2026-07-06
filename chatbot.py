import requests


def load_syllabus():

    with open("syllabus.txt", "r", encoding="utf-8") as f:
        return f.read()


def build_prompt(question):

    syllabus = load_syllabus()

    prompt = f"""
You are a Smart FAQ chatbot.

Answer only using this syllabus.

Syllabus:
{syllabus}

Question:
{question}

Answer:
"""

    return prompt


def ask_llm(question):

    prompt = build_prompt(question)

    url = "http://localhost:11434/api/generate"

    data = {
        "model": "phi3",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=data)

    return response.json()["response"]


if __name__ == "__main__":

    print("FAQ Chatbot")

    while True:

        q = input("Ask: ")

        if q == "exit":
            break

        print(ask_llm(q))