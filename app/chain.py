from langchain.chains import RetrievalQA
from langchain_google_genai import ChatGoogleGenerativeAI

def get_qa_chain(vectorstore):
    """Create a RetrievalQA chain using Gemini Pro for generation.

    The vectorstore should be a LangChain Chroma instance.
    """
    llm = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.0)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=False,
    )
    return qa_chain
