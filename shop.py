from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    print("this is fastapi message muhammedosdfsofm", flush=True)
    return {"message": "Hello World"}