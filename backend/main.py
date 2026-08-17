from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "FarmGaurd backend is running"}

@app.get("/api/health")
def health_check():
    return {"status": "ok"}