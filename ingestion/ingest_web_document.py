from ingestion.chunker import chunk_web_document
from ingestion.normalizer import normalize_web_content
from ingestion.vector_store import store_documents

def ingest_web_document(raw_content: str, source_url):

    # 1. Normalize raw webpage
    document = normalize_web_content(raw_content=raw_content, source_url=source_url,)

    # 2. Convert document into chunks
    chunks = chunk_web_document(document)

    # 3. Generate embeddings + store in MongoDB
    store_documents(chunks)

    return document