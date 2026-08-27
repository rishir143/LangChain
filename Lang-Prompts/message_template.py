from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human', '{query}')
])

chat_history = [
    HumanMessage(content="I want to request a refund for my order #12345."),
    AIMessage(content="Your refund request for order #12345 has been initiated. It will be processed in 3-5 business days.")
]
# load the chat history
with open('Lang-Prompts/Chat_history.txt') as f:
    chat_history.extend(f.readlines())


print(chat_history)


# create the prompt
prompt = chat_template.invoke(
    {'chat_history': chat_history, 'query': 'Where is my return'})

print(prompt)
