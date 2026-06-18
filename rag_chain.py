from langchain.chains import RetrievalQA
from langchain_community.llms import LlamaCpp
from langchain.prompts import PromptTemplate
from config import MODEL_PATH

def get_rag_chain(vector_store):
    llm = LlamaCpp(
        model_path=MODEL_PATH,
        temperature=0.7,
        max_tokens=512,
        n_ctx=5120,
        top_p=0.95,
        n_threads=8,
        n_batch=128,
        f16_kv=True,
        verbose=False
    )

    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    # Custom MCQ-friendly prompt
    prompt_template = PromptTemplate(
        input_variables=["context", "question"],
        template="""
Use the following context to generate a multiple-choice quiz.

Context:
{context}

Instruction:
{question}
"""
    )

    rag_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt_template}
    )

    return rag_chain
