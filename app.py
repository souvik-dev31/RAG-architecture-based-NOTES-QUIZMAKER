import nest_asyncio
nest_asyncio.apply()
import streamlit as st
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from rag_chain import get_rag_chain
from quiz_generator import generate_mcq_prompt
from config import EMBED_MODEL

def load_vectorstore():
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    vectordb = FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True,
    )
    return vectordb

def main():
    st.title("📚 Quiz Generator Bot")

    # Load vector store once on app start
    vectordb = load_vectorstore()
    rag_chain = get_rag_chain(vectordb)
    
    # User input: topic + number of questions
    topic = st.text_input("Enter a topic for the quiz", "Photosynthesis")
    num_q = st.number_input("Number of MCQs to generate", min_value=2, max_value=10, value=5)

    if st.button("Generate Quiz"):
        with st.spinner("Generating MCQs..."):
            user_prompt = generate_mcq_prompt(num_questions=num_q)
            query = f"{user_prompt}\n\nTopic: {topic}"
            result = rag_chain.invoke({"query": query}) 
        st.subheader(" Generated Quiz")
        st.text(result)

if __name__ == "__main__":
    main()
