from utils.mongodb_client import get_researcher_collection


def test_researcher_database_connection():
    collection = get_researcher_collection()

    collection.database.client.admin.command("ping")

    print("\nMongoDB Atlas connection successful!")
    print(f"Database: {collection.database.name}")
    print(f"Collection: {collection.name}")

    assert collection.database.name == "rag_database"
    assert collection.name == "researcher_knowledge_base"