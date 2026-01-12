import uuid
from llama_index.vector_stores.milvus import MilvusVectorStore
from llama_index.core.storage.storage_context import StorageContext
from llama_index.core import VectorStoreIndex
from typing import List, Any


async def create_index_with_milvus(nodes: List[Any]) -> VectorStoreIndex:
    """
    Create a vector index using Milvus vector store for the given nodes.

    This function creates a unique collection name, initializes a Milvus vector store,
    and builds a VectorStoreIndex for efficient similarity search and retrieval.

    Args:
        nodes (List[Any]): List of document nodes to be indexed

    Returns:
        VectorStoreIndex: Configured vector index with Milvus backend

    Raises:
        Exception: If index creation fails (handled by caller with fallback)
    """

    unique_collection_id = uuid.uuid4().hex
    collection_name = f"code_chat_{unique_collection_id}"
    vector_store = MilvusVectorStore(collection_name=collection_name, overwrite=True)

    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    index = VectorStoreIndex(nodes=nodes, storage_context=storage_context)

    return index
