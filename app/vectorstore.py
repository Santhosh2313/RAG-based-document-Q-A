from chromadb import PersistentClient
from langchain.vectorstores import Chroma
from langchain.embeddings.base import Embeddings
from pathlib import Path


def get_vectorstore(embeddings: Embeddings):
    """Create or load a persistent Chroma vectorstore.

    The vectorstore is persisted under the ./data/chroma directory.
    """
    chroma_path = Path("./data/chroma")
    chroma_path.mkdir(parents=True, exist_ok=True)
    client = PersistentClient(path=str(chroma_path))
    # Chroma wrapper expects collection name; use a default name.
    vectorstore = Chroma(client=client, collection_name="rag_collection", embedding_function=embeddings)
    return vectorstore
