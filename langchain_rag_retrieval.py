# import os
# os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

# from langchain_chroma import Chroma
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_groq import ChatGroq
# # langchain library has been restructured recently. Use langchain_classic for older imports as mentioned below.
# from langchain_classic.chains import RetrievalQA
# os.environ["GROQ_API_KEY"] = ""
# # configuration
# vector_db_path = "C:/Users/sai/Documents/genAI/using_rag_vectordb/vector_db"
# collection_name  = "document_collection"
# # loading the embedding model - default model
# embedding = HuggingFaceEmbeddings()
# # initialize groq llm
# llm = ChatGroq(
#     model="llama-3.1-8b-instant",
#     temperature=0.0
# )
# vector_store = Chroma(
#     collection_name=collection_name,
#     embedding_function=embedding,
#     persist_directory=vector_db_path
# )
# retriever = vector_store.as_retriever()
# # create the retrieval QA chain
# qa_chain = RetrievalQA.from_chain_type(
#     llm=llm,
#     chain_type="stuff",
#     retriever=retriever,
#     return_source_documents=True
# )
# query = "What does the document say about Adaptive Radiation?"
# response = qa_chain.invoke({"query":query})
# print(response["result"])
# print("-*"*80)
# query2 = "what is radiation and tell me how we're using in real world?"
# response = qa_chain.invoke({"query":query2})
# print(response["result"])


# for source in response["source_documents"]:
#     print(source.metadata)

import os
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain.chains import retrieval_qa
os.environ["groq_api_key"] = "your_groq_api_key_here"

#setting up configuration
vector_db_path=""
collection_name="document_collection"

#load the embedding model
embedding = HuggingFaceEmbeddings()

#load llm

llm = ChatGroq(
    model = "llama-3.1-8b-instant"
    temperature = 0.3

)
#setting the vector store
vector_store = chroma(
    collection_name = collection_name,
    embedding = embedding,
    persist_directory = vector_db_path
)
retriever = vector_store.as retriever()

#now create the retrieval qa chain
qa_chain= retrieval_qa.from_chain_type(
    llm = llm,
    chain_type = "stuff"
    retriever = retriever,
    return_source_documents = True
)
query = ""
response = qa_chain.invoke({"query":query})
print(response["results"])
print("-*"*80)
