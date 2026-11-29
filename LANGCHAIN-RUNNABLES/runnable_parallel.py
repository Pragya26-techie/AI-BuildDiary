from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel

load_dotenv()

# 2 runnables bnayenge, ek ka kam hoga tweet generate krna aue ek ka kaam hoga linkding post generate krna same topic pe
prompt1 = PromptTemplate(
    template='generate a tweet about  {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='generate a linkdin post about  {topic}',
    input_variables=['topic']
)

model = ChatOllama(model="llama3.2:1b")

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'tweet':RunnableSequence(prompt1, model, parser),
    'linkedin':RunnableSequence(prompt2,model,parser)
}
)

result = parallel_chain.invoke({'topic':'not getting job interview'})
print(result['tweet'])
print(result['linkedin'])
