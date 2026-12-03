import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import ollama 
from .config import MODEL, SYSTEM_PROMPT, TEMPERATURE

app = FastAPI(title="PM Copilot")

class ChatRequest(BaseModel):
    question: str
    conversation_id: str | None = None
    
class chatResponse(BaseModel):
    answer: str
    conversation_id: str 
    
    
conversations: dict[str, list[dict]] = {}

@app.post("/chat", response_model=chatResponse)
def chat(request: ChatRequest):
    conversation_id = request.conversation_id 
    
    if conversation_id is None:
        conversation_id = str(uuid.uuid4())
        conversations[conversation_id] = [{"role": "system", "content": SYSTEM_PROMPT}]
    elif conversation_id not in conversations:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    messages = conversations[conversation_id]
    messages.append({"role": "user", "content": request.question})
    
    print(f"[{conversation_id}] mensajes en el historial: {len(messages)}")
    
    response = ollama.chat(
        model=MODEL,   
        messages=messages,
        options={"temperature": TEMPERATURE},
    )
    
    answer = str(response.message.content)
    messages.append({"role": "assistant", "content": answer})
    
    return chatResponse(answer=answer, conversation_id=conversation_id)