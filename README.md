# 🧠 Semantic Search on Files with LangChain

This project demonstrates how to build a **semantic search system** using [LangChain](https://www.langchain.com/).  
Unlike traditional keyword search, semantic search understands the **meaning** of queries and retrieves the most relevant results.

## 🔹 Features
- Convert documents/code into vector embeddings  
- Store embeddings in a vector database (FAISS/Pinecone/etc.)  
- Build a retriever pipeline with LangChain  
- Run queries and get context-aware results  

## 📖 What I Learned
- Using **LangChain retrievers** and `@chain` for batching queries  
- Importance of **text splitters** and overlapping chunks to preserve context  
- Working with **vector databases** for similarity search  
- Difference between **syntactic search (keywords)** vs. **semantic search (meaning-based)**  
- Structuring documents/code with metadata for better retrieval  

## 🚀 Next Steps
- Extend to handle full codebases with code-aware splitters  
- Add RAG (Retrieval-Augmented Generation) for answering questions using LLMs  
- Explore async queries for parallel performance  

---
