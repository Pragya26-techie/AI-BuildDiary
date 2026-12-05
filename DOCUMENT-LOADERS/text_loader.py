from langchain_community.document_loaders import TextLoader

loader = TextLoader("../data/speech.txt",encoding=
                    'utf-8')

docs = loader.load()
# print(docs)
# print(docs[0].page_content)
# print(docs[0].metadata)

# creating chain
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOllama(model="llama3.2:1b")
prompt = PromptTemplate(template='Write a summary for the following text \n {topic}',
    input_variables = ['topic']
)

parser = StrOutputParser()

chain = prompt | model | parser
print(chain.invoke({'topic':docs[0].page_content}))