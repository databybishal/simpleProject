from fastapi import FastAPI

app = FastAPI()


@app.get("/home")
def home():
    return {"Message": "FastAPI is running"}