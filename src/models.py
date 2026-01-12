from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.core import PromptTemplate


def get_ollama_embedding() -> OllamaEmbedding:
    """
    Get the Ollama embedding model for text vectorization.

    Returns:
        OllamaEmbedding: Configured embedding model using bge-m3:567m
    """
    return OllamaEmbedding(model_name="bge-m3:567m")


def get_ollama_llm() -> Ollama:
    """
    Get the Ollama language model for text generation.

    Returns:
        Ollama: Configured LLM using qwen3-coder:480b-cloud model
    """
    return Ollama(model="qwen3-coder:480b-cloud")


def get_prompt_template() -> PromptTemplate:
    """
    Get the custom prompt template for code analysis queries.

    The template instructs the model to answer based on provided context,
    use general knowledge when context is insufficient, and maintain
    a step-by-step reasoning approach.

    Returns:
        PromptTemplate: Configured prompt template for query processing
    """

    prompt_tmpl_str = (
        "Context information is below.\n"
        "---------------------\n"
        "{context_str}\n"
        "---------------------\n"
        "Given the context information above, I want you to think step by step to answer the query in a crisp manner. "
        "First, carefully check if the answer can be found in the provided context. "
        "If the answer is available in the context, use that information to respond. "
        "If the answer is not available in the context or the context is insufficient, "
        "you may use your own knowledge to provide a helpful response. "
        "Only say 'I don't know!' if you cannot answer the question using either the context or your general knowledge.\n"
        "Query: {query_str}\n"
        "Answer: "
    )

    qa_prompt_tmpl = PromptTemplate(prompt_tmpl_str)

    return qa_prompt_tmpl
