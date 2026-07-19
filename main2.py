from fastapi import FastAPI, Request
import uvicorn

app = FastAPI()

@app.get("/healthcheck/")
def healthcheck():
    return {"message": "Health - OK"}

@app.post("/healthcheck/")
async def healthcheck_post(request: Request):
    body = await request.body.json()
    return {"received_body": body}

if __name__ == "__main__":
    uvicorn.run(app, port=8080)
