#!/usr/bin/env python3
"""
Local Knowledge Base using LlamaIndex + llama.cpp

This script creates a queryable knowledge base from your local documents.
All processing happens on your machine - no data leaves your computer.

Features:
    - Incremental ingestion: only new/modified files are processed
    - Local persistence: index is saved to disk
    - Semantic search: find relevant content by meaning

Usage:
    # Ingest documents (no LLM needed):
    python knowledge_base.py ingest

    # Query (requires llama-server running):
    python knowledge_base.py query "What are the main themes?"

    # Search only (no LLM, just retrieval):
    python knowledge_base.py search "methodology"
"""

import hashlib
import json
import sys
from pathlib import Path

from llama_index.core import (
    VectorStoreIndex,
    SimpleDirectoryReader,
    Settings,
    StorageContext,
    load_index_from_storage,
)
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.openai_like import OpenAILike


# =============================================================================
# Configuration
# =============================================================================

NOTES_DIR = Path("./notes")
STORAGE_DIR = Path("./storage")
HASH_FILE = STORAGE_DIR / "file_hashes.json"
LLAMA_SERVER_URL = "http://localhost:8080/v1"
EMBEDDING_MODEL = "Alibaba-NLP/gte-multilingual-base"


# =============================================================================
# Setup
# =============================================================================

def setup_embedding():
    """Configure embedding model (runs locally)."""
    Settings.embed_model = HuggingFaceEmbedding(
        model_name=EMBEDDING_MODEL,
        trust_remote_code=True,
    )


def setup_llm():
    """Configure LLM (requires llama-server running)."""
    Settings.llm = OpenAILike(
        api_base=LLAMA_SERVER_URL,
        api_key="not-needed",
        model="local-model",
        is_chat_model=True,
        timeout=120,
    )


# =============================================================================
# Ingestion (incremental)
# =============================================================================

def get_file_hash(path: Path) -> str:
    """Get MD5 hash of file contents."""
    return hashlib.md5(path.read_bytes()).hexdigest()


def load_hashes() -> dict:
    """Load saved file hashes."""
    if HASH_FILE.exists():
        return json.loads(HASH_FILE.read_text())
    return {}


def save_hashes(hashes: dict):
    """Save file hashes."""
    HASH_FILE.write_text(json.dumps(hashes, indent=2))


def ingest(notes_dir: Path = None) -> int:
    """
    Ingest documents from notes_dir (or default NOTES_DIR).
    Only processes new or modified files (using file hash tracking).
    Returns number of documents processed.
    """
    setup_embedding()

    notes_dir = notes_dir or NOTES_DIR
    if not notes_dir.exists():
        notes_dir.mkdir(parents=True)
        print(f"Created {notes_dir}/ - add your documents there and run again.")
        return 0

    STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    # Get all markdown and text files
    all_files = []
    for ext in ("*.md", "*.txt"):
        all_files.extend(notes_dir.rglob(ext))
    all_files = [f for f in all_files if not f.name.startswith(".")]

    if not all_files:
        print(f"No .md or .txt files found in {notes_dir}/")
        return 0

    # Load previous hashes
    old_hashes = load_hashes()
    new_hashes = {}
    files_to_process = []

    # Check which files are new/modified
    for f in all_files:
        file_key = str(f.relative_to(notes_dir))
        file_hash = get_file_hash(f)
        new_hashes[file_key] = file_hash

        if file_key not in old_hashes or old_hashes[file_key] != file_hash:
            files_to_process.append(f)

    print(f"Found {len(all_files)} files, {len(files_to_process)} new/modified.")

    if not files_to_process:
        print("No changes detected. Index is up to date.")
        return 0

    # Read only new/modified documents
    documents = SimpleDirectoryReader(
        input_files=[str(f) for f in files_to_process],
    ).load_data()

    print(f"Indexing {len(documents)} documents...")

    # Build/update index
    if (STORAGE_DIR / "docstore.json").exists():
        print("Updating existing index...")
        storage_context = StorageContext.from_defaults(persist_dir=str(STORAGE_DIR))
        index = load_index_from_storage(storage_context)
        for doc in documents:
            index.insert(doc)
    else:
        print("Building new index...")
        index = VectorStoreIndex.from_documents(documents, show_progress=True)

    index.storage_context.persist(str(STORAGE_DIR))
    save_hashes(new_hashes)

    print(f"Index saved to {STORAGE_DIR}/")
    print(f"Processed {len(documents)} documents.")

    return len(documents)


# =============================================================================
# Search & Query
# =============================================================================

def load_index() -> VectorStoreIndex:
    """Load existing index from disk."""
    if not (STORAGE_DIR / "docstore.json").exists():
        print("No index found. Run 'ingest' first.")
        sys.exit(1)
    storage_context = StorageContext.from_defaults(persist_dir=str(STORAGE_DIR))
    return load_index_from_storage(storage_context)


def search(query: str, top_k: int = 5) -> list:
    """
    Semantic search - returns relevant chunks without LLM.
    """
    setup_embedding()
    index = load_index()

    retriever = index.as_retriever(similarity_top_k=top_k)
    results = retriever.retrieve(query)

    return results


def query(question: str, top_k: int = 3) -> str:
    """
    Query with LLM - retrieves context and generates answer.
    Requires llama-server running.
    """
    setup_embedding()
    setup_llm()
    index = load_index()

    query_engine = index.as_query_engine(similarity_top_k=top_k)
    response = query_engine.query(question)

    return str(response)


def list_docs() -> list:
    """List all indexed documents."""
    hashes = load_hashes()
    return list(hashes.keys())


def clear() -> bool:
    """Clear the index and all stored data."""
    import shutil
    if STORAGE_DIR.exists():
        shutil.rmtree(STORAGE_DIR)
        print(f"Cleared {STORAGE_DIR}/")
        return True
    print("No index to clear.")
    return False


# =============================================================================
# CLI
# =============================================================================

def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Local Knowledge Base",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Commands:
    ingest              Index documents (incremental)
    search <query>      Semantic search (no LLM needed)
    query <question>    Ask a question (requires llama-server)
    list                List indexed documents
    clear               Clear the index

Examples:
    python knowledge_base.py ingest
    python knowledge_base.py ingest --dir /path/to/documents
    python knowledge_base.py search "OCR challenges"
    python knowledge_base.py query "What are the main themes?"
    python knowledge_base.py list
    python knowledge_base.py clear
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # ingest command
    ingest_parser = subparsers.add_parser("ingest", help="Index documents")
    ingest_parser.add_argument("-d", "--dir", type=Path, default=None, help="Directory to index (default: ./notes/)")

    # search command
    search_parser = subparsers.add_parser("search", help="Semantic search")
    search_parser.add_argument("query", help="Search query")
    search_parser.add_argument("-k", "--top-k", type=int, default=5, help="Number of results")

    # query command
    query_parser = subparsers.add_parser("query", help="Ask a question")
    query_parser.add_argument("question", help="Question to ask")
    query_parser.add_argument("-k", "--top-k", type=int, default=3, help="Number of context chunks")

    # list command
    subparsers.add_parser("list", help="List indexed documents")

    # clear command
    subparsers.add_parser("clear", help="Clear the index")

    args = parser.parse_args()

    if args.command == "ingest":
        ingest(notes_dir=args.dir)

    elif args.command == "search":
        print(f"\nSearching: {args.query}\n")
        print("-" * 50)
        results = search(args.query, top_k=args.top_k)
        for i, r in enumerate(results, 1):
            print(f"\n[{i}] Score: {r.score:.3f}")
            print(f"Source: {r.node.metadata.get('file_name', 'unknown')}")
            print(f"{r.node.text[:300]}...")

    elif args.command == "query":
        print(f"\nQuestion: {args.question}\n")
        print("-" * 50)
        try:
            answer = query(args.question, top_k=args.top_k)
            print(f"\n{answer}\n")
        except Exception as e:
            if "connection" in str(e).lower():
                print("Error: Cannot connect to llama-server.")
                print("Make sure it's running: llama-server --model <path> --port 8080")
                sys.exit(1)
            raise

    elif args.command == "list":
        docs = list_docs()
        if docs:
            print(f"\nIndexed documents ({len(docs)}):\n")
            for doc in docs:
                print(f"  - {doc}")
        else:
            print("No documents indexed yet.")

    elif args.command == "clear":
        clear()

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
