
import os,hmac
from fastapi import FastAPI,Request
from api._common import response,make_token
app=FastAPI()
@app.post("/")
async def handler(request:Request):
    data=await request.json()
    user=str(data.get("username","")); password=str(data.get("password",""))
    good_user=hmac.compare_digest(user,os.environ.get("ADMIN_USERNAME","not-set"))
    good_pass=hmac.compare_digest(password,os.environ.get("ADMIN_PASSWORD","not-set"))
    if not (good_user and good_pass): return response({"error":"Invalid username or password"},401)
    try: return response({"token":make_token(user),"expiresIn":28800})
    except Exception as e: return response({"error":str(e)},500)
