from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001", output_dimensionality=32)

document = [
    "Delhi is the Capital of the india",
    "Bhopal is the capital of the madhya pradesh",
    "Paris is the capital of the France"
]

doc_result = embedding.embed_documents(document)
print(str(doc_result[:10]))
