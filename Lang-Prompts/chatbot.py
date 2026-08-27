from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash")

chat_history = [
    SystemMessage(content="You are a helpful Ai assistant")
]

chain = model | StrOutputParser()  # there should be error - () on this

while True:
    user_input = input('You : ')
    chat_history.append(HumanMessage(content=user_input))
    if user_input.lower() == 'exit':
        break
    result = chain.invoke(chat_history)
    chat_history.append(AIMessage(content=result))
    print('Ai : ', result)


print(chat_history)

# chathistory
# clean format
