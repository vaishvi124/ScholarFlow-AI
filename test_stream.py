from llm import stream_ai

messages = [
    {
        "role": "user",
        "content": "Explain RAG in simple words with an example."
    }
]

for text in stream_ai(messages):
    print(text, end="", flush=True)

print()