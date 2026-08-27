from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import load_prompt

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash")

st.header('Reasearch Tool')

paper_input = st.selectbox("Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers",
                           "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"])

style_input = st.selectbox("Select Explanation Style", [
                           "Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"])

length_input = st.selectbox("Select Explanation Length", [
                            "Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"])

template = load_prompt('Lang-Prompts/template.json')


if st.button('Summarize'):
    chain = template | model
    result = chain.invoke({
        'paper_input': paper_input,
        'style_input': style_input,
        'length_input': length_input
    })
    # Check if the output is a list of blocks (which Gemini often returns)
    if isinstance(result.content, list):
        # Grab the "text" value from the very first block [0]
        clean_text = result.content[0]["text"]
    else:
        # If it's already a standard string, just use it
        clean_text = result.content

    # Use st.markdown instead of st.write to make the math formulas and code blocks look perfect!
    st.markdown(clean_text)
