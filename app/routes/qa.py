from fastapi import APIRouter

from app.routes.search import get_qa_chain
router = APIRouter()
qa_chain = get_qa_chain()
@router.get("/")
async def qa(query: str):
    result = qa_chain.invoke(query)
    return {
        "query": query,
        "answer": result["result"],
        "sources": [doc.page_content for doc in result["source_documents"]]
    }