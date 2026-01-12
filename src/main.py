from llama_index.core import Settings
from llama_index.core import VectorStoreIndex
from llama_index.core.query_engine import BaseQueryEngine
from src import cloner, reader, vector_store, models

from streamlit.delta_generator import DeltaGenerator

import os
import nest_asyncio

nest_asyncio.apply()


async def main(
    repo_url: str, file_types: dict, message_container: DeltaGenerator
) -> BaseQueryEngine:
    """
    Main application logic for setting up the code repository and creating a query engine.

    This function clones the specified repository, parses all supported file types,
    creates vector embeddings, and sets up a query engine for code analysis.

    Args:
        repo_url (str): The URL of the git repository to clone.
        file_types (dict): Mapping of file extensions to programming languages.
        message_container (DeltaGenerator): Streamlit container for displaying messages.

    Returns:
        BaseQueryEngine: Configured query engine for answering questions about the code

    Raises:
        Exception: If repository cloning or processing fails
    """

    repo_path = cloner.clone_repository(repo_url)
    message_container.success(f"Repository cloned successfully to: {repo_path}")

    input_dir = os.path.join(os.getcwd(), repo_path)
    nodes = []

    for ext, language in file_types.items():
        nodes += reader.parse_files(ext, language, input_dir)

    Settings.embed_model = models.get_ollama_embedding()

    try:
        index = await vector_store.create_index_with_milvus(nodes)
    except:
        index = VectorStoreIndex(nodes=nodes)

    Settings.llm = models.get_ollama_llm()

    query_engine = index.as_query_engine(streaming=True, similarity_top_k=4)
    template = models.get_prompt_template()
    query_engine.update_prompts(template)

    if nodes:
        message_container.success("Data loaded successfully!!")
    else:
        message_container.write("No data found, check if the repository is not empty!")
    return query_engine
