from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/healthz")
def health():
    return {"ok": True}

@app.get("/api/hello")
def hello():
    return {"msg": "Hello from backend", "env": os.getenv("APP_ENV","dev")}
