from fastapi import FastAPI

app = FastAPI(title="Coffee Brew Log")

@app.get("/")
def read_root():
    return {"message": "Coffee log API is alive"}

@app.get("/health")
def health_check():
    return {"status": "ok"}