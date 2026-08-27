from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate([
    ('system', 'you are a helpful {domain} expert'),
    ('human', 'Tell me about {topic}')
])

prompt = chat_template.invoke(
    {'domain': 'cricket', 'topic': 'Highest wicket in the match'})

print(prompt)
