from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from agent_setup import agent, Context

app = FastAPI()

@app.get("/")
async def read_root():
    return FileResponse("static/index.html")

# Serve static files (HTML, JS, CSS)
app.mount("/static", StaticFiles(directory="static", html=True), name="static")

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    answer: str
    code_sample: str

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        config = {"configurable": {"thread_id": "web_session"}}
        response = agent.invoke(
            {"messages": [{"role": "user", "content": request.message}]},
            config=config,
            context=Context(user_id="web_user")
        )
        res = response['structured_response']
        return ChatResponse(answer=res.answer, code_sample=res.code_sample)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
