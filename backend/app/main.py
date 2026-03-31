from fastapi import FastAPI

app = FastAPI(title="Wonder API")


@app.get("/health")
def health():
    return {"status": "ok"}
