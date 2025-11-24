import os
import chromadb
from dotenv import load_dotenv

load_dotenv()

class VectorStore:
    def __init__(self):
        self.client = chromadb.CloudClient(
            api_key=os.getenv("CHROMADB_API_KEY"),
            tenant=os.getenv("CHROMADB_TENANT"),
            database=os.getenv("CHROMADB_DATABASE"),
        )
        self.collection = self.client.get_or_create_collection("pdf_content")

    def add_documents(self, documents):
        # Assuming documents is a list of strings
        self.collection.add(
            documents=documents,
            ids=[str(i) for i in range(len(documents))]
        )

# Instantiate the vector store
vector_store = VectorStore()

def add_documents_to_vector_store(documents):
    vector_store.add_documents(documents)
