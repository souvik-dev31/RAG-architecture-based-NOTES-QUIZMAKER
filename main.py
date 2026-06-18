from config import EMBED_MODEL
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from rag_chain import get_rag_chain
from quiz_generator import generate_mcq_prompt

def main():
    print("Loading from vector store")
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    vectordb = FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True
    )

    print("Loading RAG chain with LLM...")
    rag_chain = get_rag_chain(vectordb)

    topic = "Electricity"
    print(f"Retrieving documents for topic: {topic}")

    print("Generating MCQ questions...")
    prompt = generate_mcq_prompt(topic=topic, num_questions=5)

    result = rag_chain.invoke({"query": prompt})
    print("Quiz Generated:\n")
    print(result['result'])

if __name__ == "__main__":
    main()
