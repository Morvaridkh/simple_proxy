from fastapi import FastAPI, Request
from typing import Dict
import requests

app = FastAPI()
session = requests.session()
headers = {'Referer': 'https://somthing.ir'}

@app.get("/")
async def root():
    return {"message": "Hello, FastAPI!"}

@app.get("/proxy")
async def proxy_request(request: Request, target: str):
    params = dict(request.query_params)
    params.pop("target", None)
    response = session.get(target, params=params, headers=headers)
    return {"status": response.status_code, "message": response.content}

@app.post("/proxy")
async def proxy_request(request: Request, target: str):
    params = dict(request.query_params)
    try:
        body = await request.json()
        params.pop("target", None)
        response = session.post(target, params=params, json=body, headers=headers) 
        return {"message": response.status_code, "response": response.text}
    except ValueError:
        return {"message": 400, "response": "There is no body for JSON"}