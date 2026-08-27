# pip install langchain-huggingface sentence-transformers
from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")


# text = "Right now i am learning embedding"
text = "Checking how much time take after model loads"
query_result = embedding.embed_query(text)

print(query_result[:5])
