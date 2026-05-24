from fastapi import FastAPI
from pydantic import BaseModel

from rag.retriever import retrieve_context
from llm.inference import run_llm
from rag.vector_store import vector_store

app = FastAPI()

# Preload sample documents into each container's vector store
sample_docs = [
    "Round Robin distributes requests equally among workers.",
    "Least Connections sends requests to the least busy worker.",
    "Load Aware Routing considers worker load before assignment.",
    "RAG retrieves relevant context before LLM inference.",
    "GPU workers process AI inference tasks in parallel."
]

for doc in sample_docs:
    vector_store.add_document(doc)


class RequestModel(BaseModel):
    id: int
    query: str


@app.post("/process")
async def process(req: RequestModel):

    context = retrieve_context(req.query)

    result = run_llm(req.query, context)

    return {
        "id": req.id,
        "result": result,
        "success": True
    }


@app.get("/health")
async def health():

    return {
        "alive": True
    }