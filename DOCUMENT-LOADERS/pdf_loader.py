from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('../data/SQL interview Questions n Answers-Easy.pdf')

docs  = loader.load()
print(docs)
print(len(docs))
print(docs[0].page_content)
print(docs[1].metadata)

# for scanned or containing other data type with text pdf
from langchain_community.document_loaders import PyMuPDFLoader
loader_p = PyMuPDFLoader("../data/Data_science.pdf")
docs1  = loader_p.load()
# print(docs)
print(docs1[0].page_content)