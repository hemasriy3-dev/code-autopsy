from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Code Autopsy is running"}