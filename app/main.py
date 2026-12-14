from fastapi import FastAPI

app = FastAPI(title="AI CHAT API", version="1.0")


@app.get("/health")
def read_root():
    return {"status": "ok"}