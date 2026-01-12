import glob
from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import CodeSplitter, MarkdownNodeParser
from typing import List, Any


def parse_files(ext: str, language: str, input_dir: str) -> List[Any]:
    """
    Parse files with a specific extension and language from the input directory.

    This function recursively searches for files with the given extension,
    loads them using appropriate parsers (CodeSplitter for code files,
    MarkdownNodeParser for markdown), and converts them to nodes for indexing.

    Args:
        ext (str): File extension to search for (e.g., '.py', '.md')
        language (str): Programming language for syntax highlighting
        input_dir (str): Directory path to search for files

    Returns:
        List[Any]: List of parsed nodes ready for vector indexing
    """
    files = glob.glob(f"{input_dir}/**/*{ext}", recursive=True)
    nodes = []

    if len(files) > 0:

        try:
            loader = SimpleDirectoryReader(
                input_dir=input_dir, required_exts=[ext], recursive=True
            )

            docs = loader.load_data()
            parser = (
                MarkdownNodeParser()
                if ext == ".md"
                else CodeSplitter.from_defaults(language=language)
            )

            nodes = parser.get_nodes_from_documents(docs)

        except:
            nodes = []

    return nodes
