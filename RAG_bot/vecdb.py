from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma


# 1. 加载law文件夹下的所有PDF文档
loader = DirectoryLoader(
    "law", 
    glob="**/*.pdf", 
    loader_cls=PyPDFLoader,
    show_progress=True
)
documents = loader.load()

print(f"成功加载 {len(documents)} 个文档片段来自law文件夹")

# 2. 拆分文本
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
texts = text_splitter.split_documents(documents)

# 3. 使用本地模型创建嵌入
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2") # 轻量级模型，适合电脑

# 4. 构建并持久化向量数据库
vector_db = Chroma.from_documents(documents=texts, embedding=embeddings, persist_directory="./law_db")
vector_db.persist()