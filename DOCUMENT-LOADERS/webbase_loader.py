from langchain_community.document_loaders import WebBaseLoader

url = "https://www.flipkart.com/apple-iphone-17-pro-max-silver-256-gb/p/itmd38e30731883a?pid=MOBHFN6YCXHMND9W&param=98765&BU=Mobile&pageUID=1796460145969"
loader = WebBaseLoader(url)


docs = loader.load()
# print(len(docs))
# print(docs[0].page_content)

from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOllama(model="llama3.2:1b")
prompt = PromptTemplate(template='Answer the follwoing question \n {question} from the following text - \n {text}',
    input_variables = ['question','text']
)

parser = StrOutputParser()

chain = prompt | model | parser
print(chain.invoke({'question':'What is the peak brightness of this product?','text':docs[0].page_content}))