from witch_doctor import WitchDoctor

from src.application.ports.repositories.mongodb.i_chat_repository import IChatRepository
from src.application.ports.repositories.vector_storage.i_pinecone_repository import (
    IPineconeRepository,
)
from src.application.ports.service.i_llama_client_service import ILlamaClientService
from src.application.ports.service.i_rag_chat_service import IRAGChatService


class RAGChatService(IRAGChatService):
    __pinecone_service: IPineconeRepository
    __llm_client_service: ILlamaClientService
    __chat_repository: IChatRepository

    @WitchDoctor.injection
    def __init__(
        self,
        pinecone_service: IPineconeRepository,
        llm_client_service: ILlamaClientService,
        chat_repository: IChatRepository,
    ):
        RAGChatService.__pinecone_service = pinecone_service
        RAGChatService.__llm_client_service = llm_client_service
        RAGChatService.__chat_repository = chat_repository

    @classmethod
    async def ask(cls, message: str) -> dict:

        # retrieve
        chunks = cls.__pinecone_service.query(message, top_k=4)
        # sources = [SourceChunk(**c) for c in chunks]

        # prompt + generate
        prompt = cls.__build_prompt(context=chunks, question=message)
        answer = cls.__llm_client_service.generate(prompt)

        return {"ai_answer": answer, "source": chunks}

    @staticmethod
    def __build_prompt(context: list[dict], question: str) -> str:
        system_prompt = (
            "You are a helpful fintech support assistant. "
            "Answer concisely using the provided context. If not covered, say you don't know."
        )

        ctx_text = "\n\n".join(
            [f"[{i+1}] {c.get("text")}" for i, c in enumerate(context)]
        )
        return f"""{system_prompt}

        Context:
        {ctx_text}

        User: {question}
        Assistant:"""
