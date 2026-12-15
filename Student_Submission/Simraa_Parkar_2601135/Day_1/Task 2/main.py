from fastapi import FastAPI
app = FastAPI()

@app.post("/add")
def demo(a:int,b:int):
    return {
        "result" : a+b
    }

@app.post("/sub")
def demo(a:int,b:int):
    return {
        "result" : a-b
    }

@app.post("/mul")
def demo(a:int,b:int):
    return {
        "result" : a*b
    }

@app.post("/div")
def demo(a:int,b:int):
    return {
        "result" : a/b
    }