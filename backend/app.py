from fastapi import FastAPI

app = FastAPI(title="V.A.Y.U API")

@app.get("/")
def home():
    return {"message": "V.A.Y.U Backend Running"}