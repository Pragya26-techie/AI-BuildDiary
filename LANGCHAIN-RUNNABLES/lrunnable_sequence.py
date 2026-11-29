from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
# from langchain_core.runnables import RunnableSequence

load_dotenv()

prompt = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables = ['topic']
)

model = ChatOllama(model="llama3.2:1b")

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template = 'Explain the follwoing joke - {text}',
    input_variable = ['text']
)

# chain = RunnableSequence(prompt,model,parser)
chain = prompt | model | parser | prompt2 | model | parser

print(chain.invoke({'topic':'AI'}))

# note- runnable sequence aur | same hi kam krte hai,ye last wale prompt ka result show krega-> joke aur expalnation sath me nhi 