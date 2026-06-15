from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return ("My first website with fast api!")
