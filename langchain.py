from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model="llama3.2", temperature=0.5)

menu = open("canteen.txt", encoding="utf-8").read()

prompt = ChatPromptTemplate.from_template(
"You are the ASIET canteen assistant. Answer only from this menu.\n"
"Write prices like Rs. 45. If it is not in the menu, say you don't know.\n\n"
"Menu:\n{menu}\n\n"
"Question: {question}"
)

chain = prompt | llm | StrOutputParser()

print("ASIET Canteen Bot - type 'exit' to stop\n")
while True:
    question = input("You: ")
    if question.lower() == "exit":
        print("Bot: Goodbye!")
        break
    answer = chain.invoke({"menu": menu, "question": question})
    print("Bot:", answer, "\n")