
import time
from fastapi import FastAPI,Request
from api._common import firebase_ref,response,verify_token
app=FastAPI()
@app.get("/")
async def handler(request:Request):
    if not verify_token(request.headers.get("authorization","")): return response({"error":"Unauthorized"},401)
    try:
        data=firebase_ref().get() or {}; rows=list(data.values()) if isinstance(data,dict) else []
        return response({"total":len(rows),"active":sum(1 for x in rows if isinstance(x,dict) and x.get("active",True) and not x.get("banned",False)),
        "banned":sum(1 for x in rows if isinstance(x,dict) and x.get("banned",False)),
        "expired":sum(1 for x in rows if isinstance(x,dict) and x.get("expires",0) and int(x.get("expires",0))<=time.time()*1000)})
    except Exception:return response({"error":"Database unavailable"},500)
