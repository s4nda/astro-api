from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv
import uvicorn

from astro_api.models.natal_chart_request import NatalChartRequest

# Load environment variables from .env file
load_dotenv()

app = FastAPI()

@app.get("/")
def healthcheck():
    return {"status": "ok"}

@app.post("/natal-chart")
async def natal_chart(payload: NatalChartRequest):
    try:
        return payload.model_dump()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("astro_api.main:app", host="127.0.0.1", port=8000, reload=True)