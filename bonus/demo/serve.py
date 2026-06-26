"""
API Server phục vụ cho Job-shadow Assistant (Tài xế công nghệ).
Sử dụng llama-cpp-python và FastAPI để deploy GGUF model.
"""

from fastapi import FastAPI
from pydantic import BaseModel
from llama_cpp import Llama
import uvicorn
import os

app = FastAPI(title="Job-shadow Assistant API")

# Thay đổi đường dẫn tới GGUF model của bạn sau khi hoàn thành NB5
MODEL_PATH = os.environ.get("MODEL_PATH", "../../gguf/lab22-dpo-Q4_K_M.gguf")

print(f"Loading model from {MODEL_PATH}...")
try:
    llm = Llama(
        model_path=MODEL_PATH,
        n_ctx=512,
        n_gpu_layers=-1, # offload to GPU if available
        verbose=False
    )
    print("Model loaded successfully!")
except Exception as e:
    print(f"Warning: Could not load model. Error: {e}")
    llm = None

class ChatRequest(BaseModel):
    prompt: str
    max_tokens: int = 100
    temperature: float = 0.2

@app.post("/chat")
def chat(request: ChatRequest):
    if not llm:
        return {"error": "Model not loaded. Check MODEL_PATH."}
        
    system_prompt = "Bạn là trợ lý cho tài xế xe ôm công nghệ. Hãy trả lời ngắn gọn dưới 50 từ, đưa ra giải pháp hành động ngay lập tức."
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": request.prompt}
    ]
    
    response = llm.create_chat_completion(
        messages=messages,
        max_tokens=request.max_tokens,
        temperature=request.temperature,
    )
    
    return {
        "reply": response['choices'][0]['message']['content'],
        "usage": response['usage']
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
