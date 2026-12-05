""" DirectoryLoader is a document loader that lets you load multiple documents from a directory folder of files.
"""

from langchain_community.document_loaders import DirectoryLoader,PyMuPDFLoader

loader = DirectoryLoader(
    path = '../data',
    glob = '*.pdf',
    loader_cls = PyMuPDFLoader
)

docs = loader.load()
# print(len(docs))
# print(docs[0].page_content)
# print(docs[0].metadata)
# print(docs[1].page_content) -->giving content from same pdf
# print(docs[1].metadata)

# dono files ke output ek sath chaiye 
import glob

files = glob.glob('../data/*.pdf')

print(files)
print("Total PDF files:", len(files))

# docs = loader.load() --> if we have small docs or want to load evrything together
docs = loader.lazy_load() # if we have too many documenst to load

for doc in docs:
    print("Source:", doc.metadata['source'])
    print("Page:", doc.metadata['page'])
    print("Content:", doc.page_content[:100])
    print("-" * 50)
