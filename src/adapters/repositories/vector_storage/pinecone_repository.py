from typing import Any

from pinecone import Pinecone, Index
from sentence_transformers import SentenceTransformer

from src.application.ports.repositories.vector_storage.i_pinecone_repository import (
    IPineconeRepository,
)


class PineconeRepository(IPineconeRepository):
    __embedder: SentenceTransformer
    __pinecone: Pinecone
    __index: Index
    __pinecone_host = config("PINECONE_HOST")

    def __init__(self, index):
        PineconeRepository.__pinecone = Pinecone(api_key="")
        PineconeRepository.__index = PineconeRepository.__pinecone.Index(
            host=PineconeRepository.__pinecone_host
        )
        PineconeRepository.__embedder = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    @classmethod
    def upsert(cls, items: list[dict[str, Any]], text_key: str = "a") -> None:
        texts = [it[text_key] for it in items]
        embs = cls.__embedder.encode(texts, normalize_embeddings=True).tolist()
        vectors = [
            {
                "id": it["id"],
                "values": embs[i],
                "metadata": {k: v for k, v in it.items() if k not in ("id", text_key)},
            }
            for i, it in enumerate(items)
        ]
        cls.__index.upsert(vectors=vectors)

    @classmethod
    def query(cls, query_text: str, top_k: int = 5) -> list[dict]:
        query_vector = cls.__embed_query_vector(query_text=query_text)
        res = cls.__index.query(vector=query_vector, top_k=top_k, include_metadata=True)
        out = []
        for m in res.matches or []:
            md = m.metadata or {}
            out.append(
                {
                    "id": m.id,
                    "text": md.get("a") or md.get("text") or "",
                    "category": md.get("category"),
                    "score": float(m.score or 0.0),
                }
            )
        return out

    @classmethod
    def __embed_query_vector(cls, query_text: str):
        query_vector = cls.__embedder.encode(
            [query_text], normalize_embeddings=True
        ).tolist()[0]
        return query_vector
