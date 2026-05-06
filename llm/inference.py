import time


def run_llm(query: str, context: str) -> str:
    """
    Simulate LLM inference with GPU processing delay.
    """
    # Simulate GPU inference latency
    time.sleep(0.2)

    return f"LLM Answer to '{query}' using [{context}]"