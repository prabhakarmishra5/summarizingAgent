import os

from langchain_openai import OpenAI
from langchain_mongodb import MongoDBAtlasVectorSearch

def get_vector_store() -> MongoDBAtlasVectorSearch:

    mongo_uri = os.environ.get("MONGODB_URI")
    openai_embedding_model = os.environ.get("OPENAI_EMBEDDING_MODEL")
    mongodb_vector_index_name = os.environ.get("MONGODB_VECTOR_INDEX_NAME")

    if not mongo_uri:
        raise ValueError("MONGODB_URI environment variable is not set.")

    if not openai_embedding_model:
        raise ValueError("OPENAI_EMBEDDING_MODEL environment variable is not set.")

    if not mongodb_vector_index_name:
        raise ValueError("MONGODB_VECTOR_INDEX_NAME environment variable is not set.")

    embedding_model = OpenAI(model=openai_embedding_model)


    vector_store = MongoDBAtlasVectorSearch(
        connection_string=mongo_uri,
        namespace="researcher.web_documents",
        embedding=embedding_model,
        index_name=mongodb_vector_index_name,
        text_key="text",
        embedding_key="embedding",
        relevance_score_key="cosine",
    )

    return vector_store

def store_documents(documents):
    vector_store = get_vector_store()
    vector_store.add_documents(documents)
    