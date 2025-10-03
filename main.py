from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message":"Welcome man on board, are you ok"}

@app.get("/concat/")
async def concat_chaines(ch1: str, ch2: str):
    return {"resultat": ch1 + ch2}