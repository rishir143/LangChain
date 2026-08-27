import os
from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq

load_dotenv(find_dotenv())

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0.7,
    max_tokens=10,
    # max_completion_tokens=10
)


response = llm.invoke("Write a 5 line poem about heartbreak")

print(response.content)
