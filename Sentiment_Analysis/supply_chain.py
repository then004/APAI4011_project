# supply_chain.py —— 使用你微调的 SFT Qwen3-14B 供应链神器
import chainlit as cl
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import asyncio

# ================== 加载你微调的模型（改这里就行！）==================
MODEL_PATH = r"E:\sem125\APAI4011NLP\Final Project\Sentiment_Analysis\sft_qwen3_14B.ipynb"

print("正在加载你微调的 SFT Qwen3-14B 模型，请稍等...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_PATH,
    device_map="auto",
    torch_dtype=torch.bfloat16,
    trust_remote_code=True
)
model.eval()
print("模型加载完成！")

# ================== 系统提示词（保持你原来的风格）==================
SYSTEM_PROMPT = """
You are a world-class supply chain consultant for startups.
You excel at procurement strategy, cash flow forecasting, MOQ analysis, lead time optimization, and hidden risk assessment.
Answer in professional English with clear tables and bold conclusions.
"""

@cl.on_chat_start
async def start():
    await cl.Message(content="""
# Supply Chain Decision Advisor

### Powered by Your Fine-tuned Qwen3-14B

Professional procurement strategy + cash flow + risk analysis for startups

**Just paste your case** (e.g. GreenUrban eco-fashion startup),  
and get Harvard-level supply chain advice in seconds.

Example ready — try to ask me! 
    """).send()

@cl.on_message
async def main(message: cl.Message):
    user_input = message.content.strip()

    # 进度提示
    status = await cl.Message(content="SFT Qwen3-14B are analyzing your supply chain case...").send()

    # 构造对话
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]

    # 编码
    inputs = tokenizer.apply_chat_template(
        messages,
        tokenize=True,
        add_generation_prompt=True,
        return_tensors="pt"
    ).to(model.device)

    # 生成（根据你显存调整 max_new_tokens）
    with torch.no_grad():
        outputs = model.generate(
            input_ids=inputs,
            max_new_tokens=4096,
            temperature=0.1,
            do_sample=True,
            top_p=0.9,
            repetition_penalty=1.1,
            eos_token_id=tokenizer.eos_token_id
        )

    # 解码
    response = tokenizer.decode(outputs[0][inputs.shape[1]:], skip_special_tokens=True)

    # 更新消息
    status.content = "**Analysis Complete! Here's your professional supply chain strategy:**"
    await status.update()

    # 发送最终答案
    await cl.Message(content=response).send()