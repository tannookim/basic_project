from fastapi import FastAPI
from starlette.responses import RedirectResponse
from starlette.staticfiles import StaticFiles

app = FastAPI()

app.mount("/view",StaticFiles(directory="view"),name="view")

@app.get("/")
def main():
    return RedirectResponse("/view/index.html")

@app.get("/one")
def step_one():
    return {"step": "one"}

@app.get("/two")
def two():
    return {"step": "two"}

@app.get("/three")
def three():
    return {"step": "three"}