import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.embeddings import HuggingFaceEmbeddings

def setup_rag_pipeline():

    print("Loading document 'info.txt'...")
    loader = TextLoader("info.txt")
    docs = loader.load()

    print("Splitting document into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    split_docs = text_splitter.split_documents(docs)

    embedding_model_name = os.getenv("EMBEDDING_MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")
    embeddings = HuggingFaceEmbeddings(model_name=embedding_model_name)

    print("Creating vector store...")
    vector_store = FAISS.from_documents(split_docs, embeddings)

    chat_model_name = os.getenv("GROQ_CHAT_MODEL", "llama-3.1-70b-versatile")
    llm = ChatGroq(model=chat_model_name)

    prompt_template = ChatPromptTemplate.from_template("""
                                    Answer the user's question based on the following context, if the context is not relevant, say 'I don't know':

                                    <context>
                                    {context}
                                    </context>

                                    Question: {input}

                                    Answer:
                                    """)

    document_chain = create_stuff_documents_chain(llm, prompt_template)

    retriever = vector_store.as_retriever()
    retrieval_chain = create_retrieval_chain(retriever, document_chain)
    
    print("Chatbot is ready!")
    return retrieval_chain

def main():
    load_dotenv()

    rag_chain = setup_rag_pipeline()
    if rag_chain is None:
        return

    print("Minu: Hello! I am Minu. How can I help you today?")
    print("Type 'exit' to quit.")

    while True:
        user_query = input("\nUser: ")
        if user_query.lower() == 'exit':
            print("Goodbye!")
            break
        
        if not user_query.strip():
            continue

        try:
            response = rag_chain.invoke({"input": user_query})
            
            print(f"Minu: {response['answer']}")
        
        except Exception as e:
            print(f"An error occurred: {e}")








if __name__ == "__main__":
    main()