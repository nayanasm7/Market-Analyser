import httpx, os

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent"

async def analyze_with_gemini(sector, data):
    prompt = f"Analyze Indian {sector} sector trade opportunities. Data: {data}"
    payload = {"contents":[{"parts":[{"text":prompt}]}]}
    async with httpx.AsyncClient() as c:
        r = await c.post(f"{URL}?key={GEMINI_API_KEY}", json=payload)
        return r.json()["candidates"][0]["content"]["parts"][0]["text"]
