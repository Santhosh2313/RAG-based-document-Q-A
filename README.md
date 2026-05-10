# RAG Document Q&A 📄🤖

[![GitHub license](https://img.shields.io/github/license/your-username/rag-doc-qa)](LICENSE)
[![GitHub issues](https://img.shields.io/github/issues/your-username/rag-doc-qa)](https://github.com/your-username/rag-doc-qa/issues)
[![GitHub stars](https://img.shields.io/github/stars/your-username/rag-doc-qa?style=social)](https://github.com/your-username/rag-doc-qa)

A **full‑stack Retrieval‑Augmented Generation (RAG)** application that lets you upload PDFs, indexes them with **ChromaDB**, and answer questions using **Google Gemini** LLMs via **LangChain**. The backend is built with **FastAPI** and a minimal static HTML front‑end.

---

## ✨ Features
- 📁 PDF upload endpoint (`/upload`) – automatically chunked and stored in a persistent vector store.
- ❓ Question‑answering endpoint (`/ask`) powered by Gemini‑Pro.
- 🗂️ Persistent ChromaDB storage under `./data/chroma`.
- 🛠️ Fully containerised – build and run with Docker.
- ⚙️ Environment configuration via `.env` (example provided).

---

## 🏗️ Architecture Overview
```
┌─────────────────────┐      ┌───────────────────────┐
│   FastAPI server    │─────▶│   LangChain chain      │
│ (app/main.py)       │      │ (app/chain.py)         │
└─────────────────────┘      └─────────────▲─────────┘
                                         │
                                         │
                               ┌─────────┴─────────┐
                               │   Gemini LLM      │
                               │ (google‑generative‑ai)│
                               └─────────────────────┘
```

---

## 🚀 Getting Started
### Prerequisites
- **Python 3.10+**
- **Git**
- (Optional) **Docker** for containerised deployment

### Clone the repository
```bash
git clone https://github.com/your-username/rag-doc-qa.git
cd rag-doc-qa
```

### Install dependencies
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Configure environment variables
Copy the example file and fill in your Gemini API key:
```bash
cp .env.example .env
# edit .env
```
`.env` should contain:
```
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

### Run the application
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```
Visit `http://localhost:8000` (static front‑end) or use tools like **cURL** / **Postman** to hit the API:
- **POST** `/upload` – form‑data with a PDF file.
- **POST** `/ask` – JSON `{ "query": "Your question" }`.

---

## 🐳 Docker (recommended for production)
A `Dockerfile` is included. Build and run:
```bash
docker build -t rag-doc-qa .
docker run -d -p 8000:8000 --env-file .env rag-doc-qa
```
The container will expose the same FastAPI API on port 8000.

---

## 📚 API Reference
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/upload` | Upload a PDF file (`multipart/form-data`). Returns the number of indexed chunks. |
| `POST` | `/ask` | Submit a JSON body with `{"query": "..."}`. Returns `{ "answer": "..." }`. |

---

## 🤝 Contributing
Contributions are welcome! Please:
1. Fork the repo.
2. Create a feature branch (`git checkout -b feature/awesome‑feature`).
3. Open a Pull Request with a clear description of changes.

---

## 📄 License
This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

---

## 🙋‍♀️ Support
If you encounter any issues, feel free to open an issue or join the discussion in the repository's **Discussions** tab.
