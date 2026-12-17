import os

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    # 只回報有沒有讀到，不要回傳 secret 本身
    return {"version": "v1", "secret_loaded": bool(os.environ.get("API_KEY"))}
