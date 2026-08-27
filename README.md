# Learning Generative AI with LangChain

This repository is my hands-on journey into **Generative AI**. I am learning how large language models work in practice and building small projects with **LangChain**, Gemini, Groq, Hugging Face models, embeddings, prompts, and Streamlit.

The goal is to learn by building: each folder explores a different GenAI concept that can later become part of larger applications such as research assistants, document search tools, and retrieval-augmented generation (RAG) systems.

## What I am learning

- Calling hosted and local language models
- Designing reusable prompts and prompt templates
- Managing chat history and conversational context
- Creating text embeddings
- Measuring document and query similarity with cosine similarity
- Connecting model output to Python applications and Streamlit interfaces
- Comparing Gemini, Groq, and Hugging Face integrations

## Projects and experiments

| Folder             | Focus                              | Example                                                   |
| ------------------ | ---------------------------------- | --------------------------------------------------------- |
| `Embedding_Model/` | Embeddings and semantic similarity | Find the document that best matches a user query          |
| `Lang-Prompts/`    | Prompt engineering and chains      | Chatbot and research-paper explanation dashboard          |
| `LLM/`             | LLM provider integrations          | Generate text with Groq or run a local Hugging Face model |
| `check_models.py`  | Model exploration                  | Check available model or integration behavior             |

### Current applications

- **Document similarity:** Embeds cricket-related documents and selects the closest document for each query using cosine similarity.
- **Chatbot:** Maintains a conversation history and sends it to a Gemini chat model.
- **Research tool:** A Streamlit app that explains well-known research papers using a selectable style and response length.
- **LLM experiments:** Small experiments with Groq and Hugging Face models.

## Setup

Create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirement.txt
```

Some experiments use Groq. Install its LangChain integration if it is not already available:

```bash
pip install langchain-groq
```

Create a `.env` file in the project root and add the keys needed by the experiment you want to run:

```env
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
HUGGINGFACEHUB_API_TOKEN=your_hugging_face_token
```

Keep `.env` private and never commit API keys to the repository.

## Run the experiments

Run these commands from the project root:

```bash
# Compare queries with embedded documents
python Embedding_Model/Document_similarity.py

# Start the Streamlit research-paper tool
streamlit run Lang-Prompts/Ui-dashboard.py

# Start the terminal chatbot, then type exit to stop
python Lang-Prompts/chatbot.py

# Run the Groq experiment
python LLM/test_groq.py
```

## Learning roadmap

1. Understand prompts, messages, model calls, and output parsers.
2. Build reliable prompt templates and multi-step LangChain chains.
3. Learn embeddings, vector stores, and similarity search.
4. Build a complete RAG application over personal documents.
5. Add evaluation, error handling, streaming, and observability.
6. Deploy a useful GenAI application with a simple user interface.

## Tech stack

Python, LangChain, LangChain Core, Google Gemini, Groq, Hugging Face Transformers, scikit-learn, NumPy, python-dotenv, and Streamlit.

This is an evolving learning repository. Experiments may change as I test new models, APIs, and GenAI application patterns.
