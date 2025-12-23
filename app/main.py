from fastapi import FastAPI, Depends, HTTPException
from slowapi.middleware import SlowAPIMiddleware
from app.rate_limiter import limiter
from app.auth import get_current_user, create_token
from app.services.search_service import fetch_market_news
from app.services.gemini_service import analyze_with_gemini
from app.utils.markdown import generate_markdown

app = FastAPI()
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

@app.post("/login")
def login(username: str):
    return {"token": create_token(username)}

@app.get("/analyze/{sector}")
async def analyze(sector: str, user: str = Depends(get_current_user)):
    news = await fetch_market_news(sector)
    analysis = await analyze_with_gemini(sector, news)
    return {"report": generate_markdown(sector, analysis)}
