# APAI4011 Online Entrepreneurship Education Platform  
**Your All-in-One AI Startup Mentor**  



| 功能                                                 | 端口   |
|------------------------------------------------------|--------|
| hub.py(hoempage)                                     | 7999   |
| chainlit_app,py(RAG_model)                           | 8000   |
| startup_web.py(business plan generator)              | 8001   |
| rag_chat_chainlit_new.py(sentiment)                  | 8002   |
| supplychain.py(last one)                             | 8003   |

---

## Quick Start

### 1. environment
```bash
Python >= 3.10
Git
Conda (recommended)
conda create -n apai4011 python=3.11 -y
conda activate apai4011

# install reqiurements
pip install chainlit==1.3.2 langchain langchain-community langchain-ollama langchain-chroma langchain-huggingface python-dotenv pandas openpyxl tqdm -i https://pypi.tuna.tsinghua.edu.cn/simple


# Ollama（download link：https://ollama.com/download）
ollama pull qwen2.5:3b      # For RAG_model


#Launch application
conda activate apai4011

# homepage
chainlit run hub.py --port 7999 -w

# RAG_model
chainlit run chainlit_app.py --port 8000 -w

# business plan
chainlit run startup_web.py --port 8001 -w

# sentiment
chainlit run rag_chat_chainlit_new.py --port 8002 -w

# last one
chainlit run supply_chain_en.py --port 8003 -w
