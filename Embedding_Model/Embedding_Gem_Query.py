# Install: pip install langchain-google-genai
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")

text = "Testing the Google Embedding"
query_result = embedding.embed_query(text)

print(query_result)
