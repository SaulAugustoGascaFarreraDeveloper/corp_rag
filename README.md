# CorpRAG — Internal Knowledge Assistant

> A production-ready RAG pipeline that turns any company's internal documents into a conversational assistant — queryable in natural language, grounded in your own data.

---

## Overview

CorpRAG is a modular internal assistant that allows employees to query technical manuals, product catalogs, support tickets, and CRM data using natural language — without searching through files manually.

Built with a **RAG (Retrieval-Augmented Generation)** pipeline: the system finds the most relevant document fragments for each query and passes them as context to a language model, which generates a grounded, accurate response.

```
User question
      ↓
ChromaDB (semantic search over internal documents)
      ↓
Top-k relevant chunks retrieved
      ↓
LLM (Qwen / Claude) generates response based on retrieved context
      ↓
Answer with cited sources
```

---

## Project Structure

```
corp_rag/
├── data/
│   └── raw/                        # Internal documents (Phase 1)
│       ├── manuals/                # Technical manuals (.md)
│       ├── catalog/                # Product catalog (.md, .json)
│       ├── support/                # Support tickets history (.jsonl)
│       ├── clients/                # CRM customer database (.csv)
│       └── faq/                    # Internal FAQ (.md)
├── embeddings/
│   └── chroma_db/                  # Vector database (auto-generated)
│       ├── chroma.sqlite3
│       └── [uuid]/
├── src/
│   ├── ingest.py                   # Document loading and chunking
│   ├── embed.py                    # Vectorization + ChromaDB storage
│   ├── retriever.py                # Semantic search (Phase 2)
│   ├── assistant.py                # RAG + LLM logic (Phase 3)
│   └── api.py                      # FastAPI server (Phase 4)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Tech Stack

| Component | Technology | Why |
|---|---|---|
| Embeddings | `paraphrase-multilingual-MiniLM-L12-v2` | Free, local, multilingual (50+ languages) |
| Vector DB | ChromaDB (persistent, local) | No external server, full data privacy |
| LLM (dev) | Qwen2.5:7b via Ollama | Free, runs locally on GPU |
| LLM (prod) | Claude API (Anthropic) | Production quality |
| API | FastAPI | Lightweight, async, auto-docs |

---

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/corp-rag.git
cd corp_rag
```

### 2. Create virtual environment
```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
# If you have an NVIDIA GPU (recommended):
pip install torch --index-url https://download.pytorch.org/whl/cu121

# Install the rest:
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the project root:
```
ANTHROPIC_API_KEY=sk-ant-...your-key-here...
LLM_BACKEND=ollama   # or "anthropic" for production
```

### 5. Install Ollama (for local LLM)
Download from [ollama.com](https://ollama.com), then pull the model:
```bash
ollama pull qwen2.5:7b
```

---

## Usage

### Phase 2 — Build the vector database
```bash
# Ingest documents and vectorize (run once, or when documents change)
python src/embed.py
```

Expected output:
```
📄 STEP 1: Ingest documents...
  ✓ technical_manual.md         → 4 chunks
  ✓ product_catalog.md          → 5 chunks
  ✓ support_tickets.jsonl       → 3 chunks
  ...
  📊 Total chunks generated: 42

✅ ChromaDB populated with 42 vectors
```

### Phase 3 — Run the assistant (coming soon)
```bash
python src/assistant.py
```

### Phase 4 — Start the API server (coming soon)
```bash
uvicorn src.api:app --reload
# API docs available at: http://localhost:8000/docs
```

---

## Document Types Supported

| Extension | Content | Loader |
|---|---|---|
| `.md` | Technical manuals, catalog, FAQ | `load_markdown` |
| `.jsonl` | Support tickets, structured records | `load_jsonl` |
| `.csv` | CRM data, tabular records | `load_csv` |

To add new document types, register a new loader in `ingest.py`:
```python
LOADERS = {
    ".md":    load_markdown,
    ".jsonl": load_jsonl,
    ".csv":   load_csv,
    ".pdf":   load_pdf,   # ← extend here
}
```

---

## Adapting to Your Domain

This project is designed to be domain-agnostic. To use it with your own company's data:

1. Replace the files in `data/raw/` with your own documents
2. Run `python src/embed.py` to rebuild the vector database
3. Update the system prompt in `assistant.py` to match your company's context
4. Deploy the FastAPI server internally

The pipeline works for any domain: legal, medical, manufacturing, retail, logistics, etc.

---

## Roadmap

- [x] Phase 1 — Internal document corpus (manuals, catalog, tickets, CRM)
- [x] Phase 2 — ChromaDB vector database + semantic search
- [ ] Phase 3 — RAG pipeline with dual LLM backend (Ollama / Claude)
- [ ] Phase 4 — FastAPI REST endpoint + basic web interface
- [ ] Phase 5 — QLoRA fine-tuning on domain-specific data

---

## Privacy

All data stays on-premises. ChromaDB runs locally — no document content is sent to external servers during indexing or search. The LLM backend can also run fully local via Ollama, making the entire pipeline air-gapped if needed.

---

## Author

Built as a portfolio project demonstrating a production-ready RAG pipeline for corporate knowledge management.  
Stack: Python · ChromaDB · sentence-transformers · Ollama · FastAPI
