from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def hello(name: str = "World") -> dict:
    return {"message": f"Hello, {name}!"}


@app.get("/goodbye")
def goodbye(name: str = "World") -> dict:
    return {"message": f"Goodbye, {name}!"}
