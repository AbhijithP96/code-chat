import streamlit as st
import gc
import asyncio
from typing import Any
from src.main import main
from src import cloner

## --------------------------------
# FILE TYPE AND LANGUAGE MAPPING
## --------------------------------

FILE_TYPES = {
    ".md": "markdown",
    ".py": "python",
    ".ipynb": "python",
    ".js": "javascript",
    ".ts": "typescript",
}


def reset_app() -> None:
    """
    Reset the application state by clearing chat messages and context.

    This function clears the conversation history and resets the query engine,
    allowing users to start fresh with a new repository or conversation.
    """
    st.session_state.messages = []
    st.session_state.context = None
    gc.collect()


## --------------------------------
# STREAMLIT UI SETUP
## --------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "query_engine" not in st.session_state:
    st.session_state.query_engine = None

st.set_page_config(page_title="Code Chat", page_icon="🤖", layout="wide")
st.title("🤖 Code Chat Application")
message_container = st.empty()

## Sidebar for repository setup

with st.sidebar:
    st.header("Set Up Repository")
    repo_url = st.text_input("Git Repository URL", "")
    # branch = st.text_input("Branch", "main")

    if st.button("Clone") and repo_url:
        if repo_url:
            try:
                owner, repo_name = cloner.get_repo_name_and_owner(repo_url)
                if cloner.validate_owener_and_repo(owner, repo_name):
                    with st.spinner(f"Loading Repository {repo_name} by {owner}"):
                        st.session_state.query_engine = asyncio.run(
                            main(repo_url, FILE_TYPES, message_container)
                        )  # Query Engine Setup
                else:
                    raise ValueError("Invalid repository owner or name.")
            except Exception as e:
                st.error(f"Error: {str(e)}")

            st.success("Setup Completed. Ready to chat!")

        else:
            st.error("Please enter a valid Git repository URL to clone.")

# Main chat interface
col1, col2 = st.columns([8, 1])

with col2:
    st.button("Clear ", on_click=reset_app, icon=":material/delete:")

with col1:
    st.header("Chat with your Code Using Qwen3-Coder")
    powered_by_html = """
        <div style='display: flex; align-items: center; gap: 10px; margin-top: -10px;'>
            <span style='font-size: 20px; color: #666;'>Powered by</span>
            <img src="https://www.llamaindex.ai/brand/llamaindex-wordmark-white.svg" width="100" height="50"> 
            <span style='font-size: 20px; color: #666;'>and</span>
            <img src="https://upload.wikimedia.org/wikipedia/commons/7/7d/Milvus-logo-color-small.png" width="100">
        </div>
    """
    st.markdown(powered_by_html, unsafe_allow_html=True)

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Handle user input
if st.session_state.query_engine:
    if prompt := st.chat_input("Type your question about the code..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        response_chunks = []
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            response = str(st.session_state.query_engine.query(prompt))
            for response_chunk in response:
                response_chunks.append(response_chunk)
                message_placeholder.markdown("".join(response_chunks))

        st.session_state.messages.append(
            {"role": "assistant", "content": "".join(response_chunks)}
        )
else:
    st.info("Please set up the repository in the sidebar to start chatting.")
