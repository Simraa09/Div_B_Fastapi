from fastapi import FastAPI
app = FastAPI()

@app.get("/greet")

def test():
    return {
        "message" : "server is running"
    }

@app.get("/health")
def test2():
    return{
        "message" : "server is healthy"
    }

@app.post("/hi")
def test():
    return {
        "message" : "server is running with post method"
    }

@app.post("/greet")
def demo(a:int,b:int):
    return {
        "result" : a+b
    }