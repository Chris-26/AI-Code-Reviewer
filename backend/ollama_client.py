from ollama import chat
from ollama import ChatResponse
from pathlib import Path

CONTEXT_LENGTH = 32768
MAX_OUTPUT_TOKENS = 4000


class InputTooLargeError(Exception):
    pass


def review_code(code):
    prompt = load_prompt()

    remaining_tokens = calculate_remaining_context(code, prompt)

    if remaining_tokens <= 0:
        raise InputTooLargeError()

    response: ChatResponse = chat(
        model="qwen2.5-coder:7b",
        messages=[
            {
                "role": "user",
                "content": prompt + code,
            },
        ],
        options={"num_predict": MAX_OUTPUT_TOKENS},
    )
    return response.message.content


def load_prompt():
    path = Path(__file__).parent / "review_prompt.txt"
    with open(path, "r") as file:
        return file.read()


def calculate_remaining_context(code, prompt):
    estimated_tokens = len(code) / 2.5
    prompt_tokens = len(prompt) / 2.5

    return CONTEXT_LENGTH - MAX_OUTPUT_TOKENS - prompt_tokens - estimated_tokens
