import os
from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq

load_dotenv(find_dotenv())

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0.7
)


response = llm.invoke("Hey Groq ! The capital of China")

print(response.content)
