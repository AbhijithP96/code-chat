# Code Chat Application

A powerful AI-powered code analysis and chat tool that allows you to clone GitHub repositories and interact with their codebase using natural language queries. Built to explore AI-assisted code understanding.

## Demo

![Code Chat Demo](demo.gif)

*Watch the demo above to see Code Chat in action analyzing the GitHub repository ClassyText [https://github.com/sitammeur/ClassyText]* 

## 🚀 Features

- **Repository Cloning**: Seamlessly clone any public GitHub repository
- **Multi-language Support**: Parse and index code in Python, JavaScript, TypeScript, Markdown, and Jupyter notebooks
- **AI-Powered Chat**: Ask questions about code structure, functionality, and implementation details
- **Vector Search**: Fast semantic search through code using embeddings
- **Streaming Responses**: Real-time AI responses for better user experience
- **Web Interface**: Clean Streamlit-based UI for easy interaction

## 🏗️ Architecture

The application uses a modular architecture:

- **Cloner**: Handles Git repository cloning and validation
- **Reader**: Parses different file types and extracts code content
- **Vector Store**: Creates and manages vector embeddings using Milvus
- **Models**: Integrates with Ollama for embeddings and LLM services
- **UI**: Streamlit-based chat interface

## 🛠️ Technologies Used

- **Frontend**: Streamlit
- **AI/ML**: LlamaIndex, Ollama (Qwen3-Coder, BGE-M3 embeddings)
- **Vector Database**: Milvus
- **Programming Languages**: Python
- **Version Control**: Git

## 📋 Prerequisites

Before running this application, ensure you have:

1. **Python 3.8+** installed
2. **Git** installed for repository cloning
3. **Ollama** running locally with required models:
   - `qwen3-coder:480b-cloud` (LLM)
   - `bge-m3:567m` (Embeddings)
4. **Milvus** vector database (optional, falls back to in-memory storage)

## 🚀 Installation

1. **Clone this repository:**
   ```bash
   git clone https://github.com/your-username/code-chat.git
   cd code-chat
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start Ollama service:**
   ```bash
   ollama serve
   ```

4. **Pull required models:**
   ```bash
   ollama pull qwen3-coder:480b-cloud
   ollama pull bge-m3:567m
   ```

## 🚀 Usage

1. **Run the application:**
   ```bash
   streamlit run app.py
   ```

2. **Access the web interface** at `http://localhost:8501`

3. **Clone a repository:**
   - Enter a GitHub repository URL in the sidebar
   - Click "Clone" to load and index the codebase

4. **Start chatting:**
   - Ask questions about the code in natural language
   - Get AI-powered explanations and insights

## � Docker Setup

This project includes a Dockerfile for containerized deployment and a bash script (`docker.sh`) to build and run the Docker image.

### Dockerfile
The `Dockerfile` sets up a container environment with all necessary dependencies and the required libraries. It copies the application code and installs dependencies from `requirements.txt`.

### Bash Script
The `docker.sh` script automates the process of building the Docker image and running the container with `--network=host` for direct network access.

**Note:** Use WSL on Windows or a Linux distribution to run the bash script.

To use Docker:
1. Ensure Docker is installed and running.
2. Run the bash script:
   ```bash
   ./docker.sh
   ```
   This will build the image named `codebot` and run the container.


## 🔧 Configuration

The application supports the following file types out of the box:
- `.py` - Python files
- `.js` - JavaScript files
- `.ts` - TypeScript files
- `.md` - Markdown files
- `.ipynb` - Jupyter notebooks

You can extend support for additional file types by modifying the `FILE_TYPES` dictionary in `app.py`.

