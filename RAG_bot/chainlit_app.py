import chainlit as cl
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents.stuff import create_stuff_documents_chain
import os
import zipfile

if not os.path.exists("law_db") and os.path.exists("law_db.zip"):
    print("正在解压向量数据库...")
    with zipfile.ZipFile("law_db.zip", 'r') as zip_ref:
        zip_ref.extractall(".")
    print("向量数据库解压完成！")

# 向量库
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vector_db = Chroma(persist_directory="./law_db", embedding_function=embeddings)
retriever = vector_db.as_retriever(search_kwargs={"k": 5})

# 关键：本地运行时用本地 Ollama
llm = ChatOllama(model="qwen2.5:3b", temperature=0.2)

# llm = ChatOllama(model="qwen2.5:3b", temperature=0.2, timeout=60)

system_prompt = (
        "You are an assistant for question-answering tasks.\n"
        "Use the following pieces of retrieved context to answer the question. If you don't know the answer, say that you don't know. \n"
        "\n\n"
        "{context}"
)
prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}"),
])

question_answer_chain = create_stuff_documents_chain(llm, prompt)
rag_chain = create_retrieval_chain(retriever, question_answer_chain)


@cl.on_chat_start
async def start():
    await cl.Message(content="""
# Basic Entrepreneurship Q&A

### Your 24/7 Startup Mentor

Ask me anything about starting a business!

**Popular questions:**
• How to register a company in Hong Kong?
• What are the best ways to raise seed funding?
• How to build a strong founding team?
• What makes a great startup idea?
• How to validate product-market fit?

Just type your question below
    """).send()


@cl.on_message
async def main(message: cl.Message):
    result = rag_chain.invoke({"input": message.content})
    await cl.Message(content=result["answer"]).send()
    
    # 显示来源
    sources = set()
    for doc in result.get("context", []):
        file = doc.metadata["source"].split("\\")[-1].split("/")[-1]
        page = doc.metadata.get("page", 0) + 1
        sources.add(f"《{file}》Page {page}")
    if sources:
        await cl.Message(content="References:\n" + "\n".join(sorted(sources))).send()