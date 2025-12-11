from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate


def main():

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_db = Chroma(persist_directory="./law_db", embedding_function=embeddings)
    retriever = vector_db.as_retriever(search_kwargs={"k": 4})

    # Loacl Ollama LLM or api
    llm = ChatOllama(model="qwen2.5:3b", temperature=0.2)

    # Prompt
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

    # RAG Chain
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)

    print("How can I help you? (enter :q to quit)\n")

    while True:
        question = input("You: ").strip()

        # The quit
        if question.lower()  == ":q":
            print("Bot: Bye!")
            break

        print("Thinking...", end="", flush=True)

        try:
            result = rag_chain.invoke({"input": question})
            answer = result["answer"]
            docs = result["context"]

            print("\r" + " " * 50 + "\r", end="")  # Remove “Thinking...”
            print(f"Bot: {answer}\n")

            if docs:
                print("Refer to:")
                seen = set()
                for i, doc in enumerate(docs, 1):
                    source = doc.metadata.get("source", "未知文件")
                    page = doc.metadata.get("page", 0) + 1
                    key = (source, page)
                    if key not in seen:
                        seen.add(key)
                        print(f"  {i}. {source} page {page}")
                print()  # 空行分隔

        except Exception as e:
            print(f"\n出错了：{e}")
            print("请确保 Ollama 正在运行（可以双击 Ollama App）\n")


if __name__ == "__main__":
    main()