import os

from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_google_genai import ChatGoogleGenerativeAI

from app.utils.embedding import get_embeddings

INDEX_DIR = "data/faiss_index"

def create_vector_store(chunks):
    embeddings = get_embeddings()
    vector_store = FAISS.from_texts(chunks, embedding=embeddings)
    os.makedirs(INDEX_DIR, exist_ok=True)
    vector_store.save_local(INDEX_DIR)
    return vector_store

def load_vector_store():
    embeddings = get_embeddings()
    return FAISS.load_local(INDEX_DIR, embeddings, allow_dangerous_deserialization=True)

def search_vector_store(query: str, k: int = 3):
    vector_store = load_vector_store()
    docs = vector_store.similarity_search(query, k=k)
    return docs



def get_qa_chain():
    # Load your vector store
    vector_store = load_vector_store()
    retriever = vector_store.as_retriever()

    # Use Gemini with API key (not ADC)
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        google_api_key="AIzaSyA9D-6Pv6XPBIBaYq0amjQyQYv0Byi-U5c",
        temperature=0,
        max_output_tokens=512,
    )

    qa = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )
    return qa
