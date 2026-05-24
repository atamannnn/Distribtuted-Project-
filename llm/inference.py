import requests
import os


# For Docker containers: use host.docker.internal to reach host's Ollama
# For local execution: use localhost
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "host.docker.internal")
OLLAMA_URL = f"http://{OLLAMA_HOST}:11434/api/generate"
MODEL_NAME = "llama3"


def run_llm(query: str, context: str) -> str:
    """
    Run real LLM inference using Ollama.
    """

    prompt = f"""
    Use the provided context to answer the question.

    Context:
    {context}

    Question:
    {query}
    """

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            },
            timeout=10  # 10 second timeout for Ollama
        )
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Ollama connection failed: {str(e)}")

    if response.status_code != 200:
        raise RuntimeError(
            f"Ollama API Error: {response.text}"
        )

    data = response.json()

    return data["response"]