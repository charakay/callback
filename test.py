from fastapi import FastAPI, Query
import requests

app = FastAPI()

@app.get("/ssrf")
def ssrf(url: str = Query(...)):
    r = requests.get(url, timeout=5)
    return {"status_code": r.status_code, "snippet": r.text[:50]}
