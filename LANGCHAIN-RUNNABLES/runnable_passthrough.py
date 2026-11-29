from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough

load_dotenv()

passthrough = RunnablePassthrough()

prompt1 = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables = ['topic']
)

model = ChatOllama(model="llama3.2:1b")

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template = 'Explain the follwoing joke - {text}',
    input_variable = ['text']
)

joke_genarator_chain = RunnableSequence(prompt1,model,parser)

parallel_chain = RunnableParallel({
    'joke':RunnablePassthrough(),
    'explanation':RunnableSequence(prompt2,model,parser)
})

final_chain = RunnableSequence(joke_genarator_chain,parallel_chain)

print(final_chain.invoke({'topic':'cricket'}))