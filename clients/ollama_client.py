from langchain_ollama import ChatOllama
from config.settings import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_MODEL_BIG

def get_ollama_client():
    return ChatOllama(
        base_url=OLLAMA_BASE_URL,
        model=OLLAMA_MODEL_BIG,
        temperature=0.0
    )
