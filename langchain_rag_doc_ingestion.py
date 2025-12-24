# from langchain_community.document_loaders import DirectoryLoader, UnstructuredFileLoader
# from langchain_text_splitters import CharacterTextSplitter
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_chroma import Chroma
# import nltk
# nltk.download("punkt_tab")
# # configuration
# docs_dir_path ="C:/Users/sai/Documents/genAI/using_rag_vectordb/sample_docs"
# vector_db_path = "C:/Users/sai/Documents/genAI/using_rag_vectordb/vector_db"
# collection_name  = "document_collection"
# # loading the embedding model
# embedding = HuggingFaceEmbeddings()
# # directory loader
# loader = DirectoryLoader(
#     path=docs_dir_path,
#     glob="./*.pdf",
#     loader_cls=UnstructuredFileLoader
# )

# # load the documents
# documents = loader.load()
# print(f"Number of documents loaded: {len(documents)}")
# # initializing the text splitter
# text_splitter = CharacterTextSplitter(
#     chunk_size=2000,
#     chunk_overlap=500
# )
# # splitting the text into smaller chunks
# text_chunks = text_splitter.split_documents(documents)
# # creating the vector store
# vector_store = Chroma.from_documents(
#     documents=text_chunks,
#     embedding=embedding,
#     persist_directory=vector_db_path,
#     collection_name=collection_name
# )

from langchain_community.document_loaders import directory_loader,unstructured_file_loader
from langchain_text_splitters import CharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import nltk
nltk.download("punkt_tab")

#configuration
docs_dir_path = " "
vector_db_path = ""
collection_name = "document collection"

#load the embedding model
embedding = HuggingFaceEmbeddings()

#directory loader
loader = DirectoryLoader(
    path = docs_dir_path,
    glob = "./*.pdf",
    loader_cls = unstructured_file_loader
)
#load the documents
documents = loader.load()
#convert the documents into smaller chunks
text_splitter = CharacterTextSplitter(
    chunk_size = 2000,
    chunk_overlap = 500
)
text_chunks = text_splitter.split_documents(documents)
#now create the vector store where the data chunks are stored

vector_store = chroma.from_documents(

    documents = text_chunks,
    embedding = embedding,
    persist_directory = vector_db_path,
    collection_name = collection_name
)



