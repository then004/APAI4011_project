# startup_web.py 
import chainlit as cl
import subprocess
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()

STARTUP_PATH = r"E:\sem125\APAI4011NLP\Final Project\StartUp_Advisor"

@cl.on_chat_start
async def start():
    await cl.Message(content="""
# Business Plan Generator

### Powered by Qwen3-Max Multi-Agent System

Enter any business idea → Get a **professional investor-grade business plan** (HTML + JSON) in 60–120 seconds

**Examples:**
• AI Legal Consultation Platform
• Premium Golf Club Membership App in Hong Kong
• Sustainable Fashion Marketplace
• Law Student Startup Incubator
• Campus Second-hand Trading Platform

Type your idea and press Enter
    """).send()

@cl.on_message
async def main(message: cl.Message):
    idea = message.content.strip()
    if len(idea) < 5:
        await cl.Message(content="Your idea is too short, please provide more details.").send()
        return

    # Directly send a success message (bypassing all update/send issues)
    await cl.Message(content=f"Starting Qwen3-Max multi-agent system...\n**Business Idea: {idea}**\n\nEstimated 60–120 seconds").send()
    def run_advisor():
        return subprocess.run([
            "python", "startup_advisor.py",
            "--business_idea", idea,
            "--format", "both"
        ], capture_output=True, text=True, cwd=STARTUP_PATH,
           encoding='utf-8', errors='replace', timeout=600)

    result = await asyncio.to_thread(run_advisor)

    if result.returncode == 0:
        await cl.Message(content="**Generation successful! Your business plan is ready!**").send()

        html_path = os.path.join(STARTUP_PATH, "business_plan.html")
        json_path = os.path.join(STARTUP_PATH, "business_plan.json")

        if os.path.exists(html_path):
            await cl.File(path=html_path, name="Business_Plan.html", display="inline").send()
        if os.path.exists(json_path):
            await cl.File(path=json_path, name="Business_Plan.json", display="inline").send()
    else:
        await cl.Message(content=f"Generation failed:\n```\n{result.stderr[-800:]}\n```").send()