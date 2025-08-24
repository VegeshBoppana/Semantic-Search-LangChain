from fastapi import APIRouter
from app.utils.vectorstore import search_vector_store, get_qa_chain

router = APIRouter()
qa_chain = get_qa_chain()

@router.get("/")
async def search(query: str, k: int = 3):
    docs = search_vector_store(query, k)
    results = [
        {"content": doc.page_content, "metadata": doc.metadata}
        for doc in docs
    ]
    return {"query": query, "results": results}

