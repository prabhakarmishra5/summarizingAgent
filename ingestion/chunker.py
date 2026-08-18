from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from models.web_document import WebDocument
from summarizingAgent.models import web_document

def chunk_web_document(document: WebDocument, ) -> list[Document]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
    )

    chunks = splitter.create_documents(
        texts=[document.content], 
        metadatas=
        [
            { 
                "title": document.title,
                "sourc_url": document.source_url,
                "source_type": document.source_type,
                "summary": document.summary,
                "topics": document.topic,
                "author": document.author,
                "publish_date": document.publish_date,
            },
        ]

    )

    return chunks
