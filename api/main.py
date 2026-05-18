from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from contextlib import asynccontextmanager
import sys
import asyncio

if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
from browser.engine import BrowserEngine
from core.sessions import create_session, get_session, update_url
      

engine = BrowserEngine()
pages = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    await engine.start()  
    yield
    await engine.stop()   
app = FastAPI(title="LightScope", lifespan=lifespan)

class NavigateRequest(BaseModel):
    url: str

@app.get("/health")
def health():
    return {"status": "ok", "service": "lightscope"}

@app.post("/session/create")
async def new_session():
    session_id = create_session()
    pages[session_id]=  await engine.browser.new_page()
    return {"session_id": session_id}

@app.post("/session/{session_id}/navigate")
async def navigate(session_id: str, req: NavigateRequest):
    session = get_session(session_id)
    if not session:
        raise HTTPException(404, "Session not found")
    page = pages[session_id]
    await page.goto(req.url)
    title = await page.title()
    return {"url": req.url, "title": title}

@app.get("/session/{session_id}/dom")
async def get_dom(session_id: str):
    session = get_session(session_id)
    if not session:
        raise HTTPException(404, "Session not found")
    
    page = pages[session_id]
    engine.page = page 
    return await engine.get_dom()
    

@app.get("/session/{session_id}/screenshot")
async def screenshot(session_id: str):
    session = get_session(session_id)
    if not session:
        raise HTTPException(404, "Session not found")
    
    img = await engine.screenshot()
    return {"screenshot": img}