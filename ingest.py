import sys
from pdf_loader import load_pdf_text
from vector_store import create_vector_store
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from config import EMBED_MODEL

def save_faiss_index(vector_store, save_path="vectorstore"):
    vector_store.save_local(save_path)
    print(f"Vector store saved at '{save_path}/'")

def main(pdf_paths):
    all_text = ""

    for pdf_path in pdf_paths:
        print(f"Loading PDF: {pdf_path}")
        text = load_pdf_text(pdf_path)
        all_text += text + "\n\n"  # Separate documents with new lines

    print("Creating vector store from all documents...")
    vectordb = create_vector_store(all_text)

    print("Saving vector store to disk...")
    save_faiss_index(vectordb)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ingest.py <pdf1> <pdf2> ...")
        sys.exit(1)

    pdf_files = sys.argv[1:]
    main(pdf_files)
