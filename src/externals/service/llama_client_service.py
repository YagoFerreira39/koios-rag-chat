import os
import requests
from src.application.ports.service.i_llama_client_service import ILlamaClientService
from decouple import config

class LlamaClientService(ILlamaClientService):
    __model: str = ("llama3.1:8b-instruct",)
    __host = config("OLLAMA_HOST", "http://localhost:11434").rstrip("/")

    @classmethod
    async def generate(cls, prompt: str) -> str:
        r = requests.post(
            f"{cls.__host}/api/generate",
            json={
                "model": cls.__model,
                "prompt": prompt,
                "temperature": 0.2,
                "stream": False,
            },
            timeout=120,
        )
        r.raise_for_status()
        return r.json().get("response", "").strip()
