
from fastapi import FastAPI, Request
from api._common import firebase_ref,response,now_ms
app=FastAPI()
@app.get("/")
async def handler(request:Request):
    try:
        key=(request.query_params.get("key") or "").strip()
        if not key: return response({"success":False,"killed":False,"banned":False,"message":"License key required","expires":0},400)
        item=firebase_ref().child(key).get()
        if not isinstance(item,dict): return response({"success":False,"killed":False,"banned":False,"message":"Invalid license key","expires":0})
        banned=bool(item.get("banned",False)); active=bool(item.get("active",True)); expires=int(item.get("expires",0) or 0)
        if banned: return response({"success":False,"killed":False,"banned":True,"message":"License banned","expires":expires})
        if not active: return response({"success":False,"killed":True,"banned":False,"message":"License deactivated","expires":expires})
        if expires and expires<=now_ms(): return response({"success":False,"killed":False,"banned":False,"message":"License expired","expires":expires})
        return response({"success":True,"killed":False,"banned":False,"message":"License Verified","expires":expires})
    except Exception: return response({"success":False,"killed":False,"banned":False,"message":"Server configuration error","expires":0},500)
