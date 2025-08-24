from fastapi import FastAPI
from app.routes import qa,upload,classify,search


app = FastAPI(title="Smart PDF/Doc Q&A Assistant")

app.include_router(upload.router,prefix="/home",tags=["Welcome to AI Assistant"])
app.include_router(search.router, prefix="/search", tags=["Search"])
app.include_router(qa.router,prefix="/qa", tags=["Q&A"])
# app.include_router(classify.router,prefix="/classify",tags=["Classification"])