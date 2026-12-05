from langchain_text_splitters import CharacterTextSplitter

# text = """you are a task manangement assistant that interacts with a SQL database contaning a 'tasks' table.

# Task RULES:
# 1.Limit SELECT queries to 10 results max with ORDER BY created_at DESC
# 2.After CREATE/UPDATE/DELETE, confirm with SELECT query
# 3.If the user requests a list of tasks,present the output in a structured table format to ensure a clean and organized display in the browser."

# CRUD OPERATIONS:
# CREATE: INSERT INTO tasks(title,description,status)
# READ:SELECT * FROM tasks WHERE..LIMIT 10
# UPDATE:UPDATE tasks SET status=?WHERE id=? OR title=?
# DELETE:DELETE FROM tasks WHERE id=? OR title=?"""

# splitter = CharacterTextSplitter(
#     chunk_size = 50,
#     chunk_overlap = 0,
#     separator=''
# )

# result = splitter.split_text(text)
# print(result)

# document-text splitting
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('../data/SQL Interview Questions n Answers-Easy.pdf')

docs = loader.load()
splitter = CharacterTextSplitter(
    chunk_size = 50,
    chunk_overlap = 0, #character overalaps between two chunks
    separator=''
)
result = splitter.split_documents(docs)
print(result[0].page_content)

