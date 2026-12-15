from openai import OpenAI
from dotenv import load_dotenv
import time

load_dotenv()

client = OpenAI()

MODEL = "gpt-4.1-mini"


def ask_ai(prompt):
    return chat_ai([
        {"role": "user", "content": prompt}
    ])


def chat_ai(messages):

    start = time.perf_counter()

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )

    elapsed = time.perf_counter() - start

    print(f"LLM response time: {elapsed:.2f}s")

    if response.usage:
        print("Input tokens:", response.usage.prompt_tokens)
        print("Output tokens:", response.usage.completion_tokens)
        print("Total tokens:", response.usage.total_tokens)

    return response.choices[0].message.content


def stream_ai(messages):

    start = time.perf_counter()
    first_token = True

    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,
        stream_options={"include_usage": True}
    )

    with stream:
        for chunk in stream:

            if chunk.usage:
                print("Input tokens:", chunk.usage.prompt_tokens)
                print("Output tokens:", chunk.usage.completion_tokens)
                print("Total tokens:", chunk.usage.total_tokens)

            if not chunk.choices:
                continue

            text = chunk.choices[0].delta.content

            if text:

                if first_token:
                    elapsed = time.perf_counter() - start
                    print(f"Time to first token: {elapsed:.2f}s")
                    first_token = False

                yield text

    elapsed = time.perf_counter() - start

    print(f"Total streaming time: {elapsed:.2f}s")