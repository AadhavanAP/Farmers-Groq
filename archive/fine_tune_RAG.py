# rag_fingpt.py
import os
import requests
import fitz  # PyMuPDF
import pathlib
from typing import List, Dict

# pip install chromadb sentence-transformers langchain openai (or your preferred client)
from langchain.text_splitter import CharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
import chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions

# ---- CONFIG ----
DATA_DIR = pathlib.Path("data")
DATA_DIR.mkdir(exist_ok=True)
CHROMA_DIR = "chroma_db"

# Official docs to fetch and index (you can add more)
DOCS = {
    "PMKISAN_operational_guidelines": "https://pmkisan.gov.in/Documents/RevisedPM-KISANOperationalGuidelines%28English%29.pdf",
    "PMFBY_operational_guidelines": "https://pmfby.gov.in/pdf/Revised_Operational_Guidelines.pdf",
    # optional: add press releases or PDFs here
}

# ---- PDF download + text extraction ----
def download_pdfs(docs: Dict[str, str], out_dir: pathlib.Path = DATA_DIR):
    downloaded = {}
    for key, url in docs.items():
        filename = out_dir / f"{key}.pdf"
        if not filename.exists():
            r = requests.get(url, stream=True, timeout=30)
            r.raise_for_status()
            with open(filename, "wb") as f:
                for chunk in r.iter_content(1024 * 32):
                    f.write(chunk)
        downloaded[key] = str(filename)
    return downloaded

def extract_text_from_pdf(pdf_path: str) -> str:
    doc = fitz.open(pdf_path)
    pages_text = []
    for p in doc:
        txt = p.get_text()
        pages_text.append(txt)
    return "\n\n".join(pages_text)

# ---- Chunking ----
def build_documents(downloaded_pdfs: Dict[str, str], chunk_size=1000, chunk_overlap=200):
    docs = []
    splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    for name, pdf_path in downloaded_pdfs.items():
        text = extract_text_from_pdf(pdf_path)
        chunks = splitter.split_text(text)
        for i, c in enumerate(chunks):
            docs.append({
                "id": f"{name}_chunk_{i}",
                "text": c,
                "meta": {"source": name, "pdf_path": pdf_path, "chunk_index": i}
            })
    return docs

# ---- Embeddings + Chroma setup ----
def create_chroma_collection(docs, persist_directory=CHROMA_DIR, collection_name="gov_docs"):
    # instantiate chroma client
    client = chromadb.Client(Settings(chroma_db_impl="duckdb+parquet", persist_directory=persist_directory))

    # choose an embedding function — replace with your prefered embedding model
    # This example uses sentence-transformers via langchain wrapper:
    hf = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    # chroma embedding adapter:
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    # create or get collection
    if collection_name in [c.name for c in client.list_collections()]:
        collection = client.get_collection(collection_name)
    else:
        collection = client.create_collection(name=collection_name, embedding_function=ef)

    # add documents in batches
    ids = [d["id"] for d in docs]
    metadatas = [d["meta"] for d in docs]
    documents = [d["text"] for d in docs]

    # add will create embeddings via the collection's embedding function
    collection.add(ids=ids, documents=documents, metadatas=metadatas)
    client.persist()
    return client, collection

# ---- Retriever ----
def retrieve_top_k(query: str, client: chromadb.Client, collection_name="gov_docs", k=4):
    collection = client.get_collection(collection_name)
    results = collection.query(query_texts=[query], n_results=k)
    # results contains 'ids', 'distances', 'metadatas', 'documents'
    retrieved = []
    for i in range(len(results["ids"][0])):
        retrieved.append({
            "id": results["ids"][0][i],
            "score": results["distances"][0][i],
            "text": results["documents"][0][i],
            "meta": results["metadatas"][0][i]
        })
    return retrieved

# ---- Generator call to fingpt (example) ----
# Here we assume your fine-tuned "fingpt" model is accessible via an HTTP API
# or via OpenAI-style API. Replace with your actual client call.
import json
import requests

FINGPT_API_URL = os.getenv("FINGPT_API_URL")  # e.g., https endpoint
FINGPT_API_KEY = os.getenv("FINGPT_API_KEY")

def call_fingpt(prompt: str, max_tokens=800, temperature=0.2):
    """
    Example POST to a generic LLM endpoint that expects JSON: {prompt, max_tokens, temperature}
    Replace with your real endpoint signature (OpenAI, HF Inference, your own server).
    """
    headers = {"Authorization": f"Bearer {FINGPT_API_KEY}", "Content-Type": "application/json"}
    payload = {
        "model": "fingpt",               # if your service expects a model field
        "prompt": prompt,
        "max_tokens": max_tokens,
        "temperature": temperature
    }
    resp = requests.post(FINGPT_API_URL, headers=headers, json=payload, timeout=60)
    resp.raise_for_status()
    out = resp.json()
    # out structure depends on your endpoint. Adapt the following line:
    return out.get("text") or out.get("generated_text") or json.dumps(out)

# ---- Helper: build prompt with retrieved context ----
def build_prompt(user_inputs: dict, retrieved_chunks: List[dict]) -> str:
    """
    user_inputs includes: risk_profile, investment_term, initial_amount, monthly_saving, language
    retrieved_chunks: list of dicts with 'text' and 'meta'
    """
    context_parts = []
    for r in retrieved_chunks:
        src = r.get("meta", {}).get("source", "unknown")
        idx = r.get("meta", {}).get("chunk_index", "")
        context_parts.append(f"==SOURCE: {src} (chunk {idx})==\n{r['text']}\n")

    context = "\n\n".join(context_parts)

    # map risk/term to human friendly text if you want; pass raw values too
    prompt = f"""
You are a rural financial advisor for Indian farmers. Use ONLY the provided CONTEXT and your financial knowledge.
If the context conflicts with general knowledge, prefer the context.

CONTEXT:
{context}

USER_INPUT:
Risk Profile: {user_inputs.get('risk_profile')}
Investment Term: {user_inputs.get('investment_term')}
Initial Amount (INR): {user_inputs.get('initial_amount')}
Monthly Saving (INR): {user_inputs.get('monthly_saving')}
Language: {user_inputs.get('language')}

INSTRUCTIONS:
- Provide a clear, actionable financial plan for a farmer based on the above.
- Cite any specific guideline or clause used from the context by writing [source: <SOURCE>].
- Provide a portfolio breakdown, recommended instruments (e.g., savings, crop insurance, emergency fund), and references to scheme rules where relevant.
- Format output in Markdown. Do NOT invent scheme details not present in the context.
- If context doesn't contain required facts (e.g., exact subsidy amounts), say "I couldn't find that in provided documents" and rely on general financial best practice.

Begin:
"""
    return prompt

# ---- Full pipeline: download -> index -> query ----
def init_and_index_all():
    downloaded = download_pdfs(DOCS)
    docs = build_documents(downloaded)
    client, collection = create_chroma_collection(docs)
    return client, collection

def get_financial_advice_rag(user_inputs: dict, client: chromadb.Client, collection_name="gov_docs"):
    # 1. Retrieve
    retrieved = retrieve_top_k(
        query = f"financial advice for {user_inputs.get('risk_profile')} farmer, term {user_inputs.get('investment_term')}",
        client = client,
        collection_name = collection_name,
        k = 4
    )

    # 2. Build prompt
    prompt = build_prompt(user_inputs, retrieved)

    # 3. Call fingpt
    response_text = call_fingpt(prompt)
    return {
        "raw_output": response_text,
        "retrieved": retrieved
    }

# If you want to run indexing separately, e.g. on startup
if __name__ == "__main__":
    print("Downloading and indexing government documents...")
    client, collection = init_and_index_all()
    print("Indexed. Collection created.")
