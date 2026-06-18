# Notes Quizmaker (RAG Architecture)

An AI-powered quiz generator that uses Retrieval-Augmented Generation (RAG) to parse PDF documents/notes and generate custom quizzes based on the content.

## 🛠️ Project Structure
* `app.py` / `main.py`: Main entry points for the application.
* `pdf_loader.py`: Handles document ingestion and text extraction.
* `vector_store.py`: Manages embedding generation and vector database indexing.
* `rag_chain.py`: Powers the retrieval and LLM prompt generation.
* `quiz_generator.py`: Formats and structures the quiz outputs.

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- LLM models
