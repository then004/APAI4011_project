# hub.py
import chainlit as cl

@cl.on_chat_start
async def start():
    await cl.Message(content="""
# APAI4011 Online Entrepreneurship Education Platform

### Your All-in-One AI Startup Mentor

**Please select a feature:**

1. **Basic Entrepreneurship Q&A**  
   Company registration • Funding • Team building • Go-to-market  
   [Click to enter →](http://localhost:8000)

2. **Business Plan Generator**  
   Input idea → Get investor-ready HTML+JSON plan in 60s  
   [Click to enter →](http://localhost:8001)

3. **Market Sentiment Analytics**  
   Analyze reviews & social media to find pain points and opportunities  
   [Click to enter →](http://localhost:8002)

4. **Supply Chain Decision Advisor**  
   Professional procurement strategy + cash flow + risk analysis  
   [Click to enter →](http://localhost:8003)

---
Powered by Chainlit • LangChain • Ollama • Qwen3-Max  
© 2025 Your Name - The University of Hong Kong
    """).send()