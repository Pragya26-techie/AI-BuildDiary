from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

# initialize the LLM
llm = ChatOllama(model='llama3.2:1b', temperature=0.7)

# create a Prompt Template
prompt = PromptTemplate(
    input_varibales = ['topic'],
    template = "Suggest a catchy blog title about {topic}"

)

# Define the input
topic = input("Enter a topic")

# format the prompt manually using PromptTemplate
formatted_prompt = prompt.format(topic = topic)

# call the LLM directly
blog_title = llm.invoke(formatted_prompt)

# print the output
print("Generated Blog Title:",blog_title)





