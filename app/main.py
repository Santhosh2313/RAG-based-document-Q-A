from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel
import os
import shutil
import uuid
from pathlib import Path

from app.vectorstore import get_vectorstore
from app.chain import get_qa_chain
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from google.generativeai import configure

app = FastAPI()

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_index():
    return FileResponse("static/index.html")

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Ensure data directory exists
DATA_DIR = Path("./data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Initialize embeddings and vectorstore lazily
_embeddings = None
_vectorstore = None
_qa_chain = None

def init_components():
    global _embeddings, _vectorstore, _qa_chain
    if _embeddings is None:
        # Gemini embeddings configuration (using gemini-pro as example)
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY not set in environment")
        configure(api_key=api_key)
        from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
        _embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        _vectorstore = get_vectorstore(_embeddings)
        _qa_chain = get_qa_chain(_vectorstore)

class Question(BaseModel):
    query: str

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    # Save file temporarily
    file_id = uuid.uuid4().hex
    file_path = DATA_DIR / f"{file_id}.pdf"
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)
    # Process PDF
    loader = PyPDFLoader(str(file_path))
    documents = loader.load()
    # Chunk
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = splitter.split_documents(documents)
    # Initialize components and add documents to vectorstore
    init_components()
    _vectorstore.add_documents(docs)
    # Cleanup uploaded file
    try:
        os.remove(file_path)
    except OSError:
        pass
    return JSONResponse(content={"detail": f"Uploaded and indexed {len(docs)} chunks."})

@app.post("/ask")
async def ask_question(question: Question):
    init_components()
    result = _qa_chain.invoke({"question": question.query})
    answer = result.get("answer") if isinstance(result, dict) else result
    return JSONResponse(content={"answer": answer})
