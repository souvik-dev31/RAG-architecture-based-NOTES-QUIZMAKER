from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from config import CHUNK_SIZE, CHUNK_OVERLAP, EMBED_MODEL

def create_vector_store(text: str):
    """
    Splits input text into chunks, embeds them, and returns a FAISS vector store.

    Args:
        text (str): Raw text from the PDF.

    Returns:
        FAISS: A LangChain-compatible vector store.
    """

    # 1. Split text into overlapping chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )
    chunks = splitter.split_text(text)

    # 2. Create embeddings using HuggingFace model
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)

    # 3. Store embeddings in FAISS vector store
    vector_store = FAISS.from_texts(chunks, embeddings)

    return vector_store
