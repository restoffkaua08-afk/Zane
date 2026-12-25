import hmac
import os
from pathlib import Path
from typing import Annotated

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.responses import FileResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel, Field

from .llm import ModelNotConfiguredError, ModelRequestError, generate_reply
from .storage import add_message, clear_history, get_history, init_db

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "web"
load_dotenv(ROOT / ".env")
app = FastAPI(title="ZANE API", version="0.1.0")
security = HTTPBasic()

@app.on_event("startup")
def startup():
    init_db()

def require_auth(credentials: Annotated[HTTPBasicCredentials, Depends(security)]):
    user = os.getenv("ZANE_AUTH_USER", "").strip()
    password = os.getenv("ZANE_AUTH_PASSWORD", "")
    if not user or not password:
        raise HTTPException(503, "Configure ZANE_AUTH_USER e ZANE_AUTH_PASSWORD no .env.")
    ok_user = hmac.compare_digest(credentials.username.encode(), user.encode())
    ok_password = hmac.compare_digest(credentials.password.encode(), password.encode())
    if not (ok_user and ok_password):
        raise HTTPException(401, "Credenciais inválidas.", headers={"WWW-Authenticate": "Basic"})
    return credentials.username

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)

@app.get("/health")
def health():
    return {"status": "ok", "service": "zane-api"}

@app.get("/")
def home(_: Annotated[str, Depends(require_auth)]):
    return FileResponse(WEB / "index.html")

@app.get("/assets/{filename}")
def assets(filename: str, _: Annotated[str, Depends(require_auth)]):
    if filename not in {"style.css", "app.js"}:
        raise HTTPException(404, "Arquivo não encontrado.")
    return FileResponse(WEB / filename)

@app.get("/api/status")
def api_status(_: Annotated[str, Depends(require_auth)]):
    return {"service": "online", "provider": "NVIDIA NIM",
            "model": os.getenv("NVIDIA_MODEL", "nvidia/nemotron-3-nano-30b-a3b"),
            "model_configured": bool(os.getenv("NVIDIA_API_KEY", "").strip()),
            "voice": "not_configured", "home_assistant": "not_connected",
            "windows_agent": "not_connected"}

@app.get("/api/history")
def history(_: Annotated[str, Depends(require_auth)]):
    return {"messages": get_history(limit=60)}

@app.post("/api/chat")
async def chat(request: ChatRequest, _: Annotated[str, Depends(require_auth)]):
    message = request.message.strip()
    if not message:
        raise HTTPException(422, "A mensagem não pode estar vazia.")
    add_message("user", message)
    try:
        answer = await generate_reply(get_history(limit=20))
    except ModelNotConfiguredError as exc:
        raise HTTPException(503, str(exc)) from exc
    except ModelRequestError as exc:
        raise HTTPException(502, str(exc)) from exc
    add_message("assistant", answer)
    return {"reply": answer, "state": "idle"}

@app.delete("/api/history")
def delete_history(_: Annotated[str, Depends(require_auth)]):
    clear_history()
    return {"status": "cleared"}
