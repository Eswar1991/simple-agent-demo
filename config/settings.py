# Configuration settings for the simple AI agent demo
import os

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
OLLAMA_MODEL_BIG = os.getenv("OLLAMA_MODEL_BIG", "batiai/gemma4-e4b:q4")
