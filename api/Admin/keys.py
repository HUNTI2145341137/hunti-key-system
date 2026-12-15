
from fastapi import FastAPI,Request
from api._common import firebase_ref,response,verify_token,generate_key,now_ms
app=FastAPI()
def authorized(r): return verify_token(r.headers.get("authorization",""))
@app.get("/")
async def get_keys(request:Request):
    if not authorized(request):return response({"error":"Unauthorized"},401)
    try:
        data=firebase_ref().get() or {}; out=[{"key":k,**v} for k,v in data.items() if isinstance(v,dict)] if isinstance(data,dict) else []
        out.sort(key=lambda x:x.get("createdAt",0),reverse=True);return response({"keys":out})
    except Exception:return response({"error":"Database unavailable"},500)
@app.post("/")
async def create_keys(request:Request):
    if not authorized(request):return response({"error":"Unauthorized"},401)
    try:
        data=await request.json(); count=max(1,min(100,int(data.get("count",1)))); expiry=int(data.get("expires",0) or 0)
        if expiry<0:return response({"error":"Invalid expiry"},400)
        ref=firebase_ref(); made=[]
        for _ in range(count):
            for _attempt in range(10):
                key=generate_key()
                if ref.child(key).get() is None:break
            ref.child(key).set({"active":True,"banned":False,"expires":expiry,"createdAt":now_ms(),"updatedAt":now_ms()})
            made.append(key)
        return response({"created":made})
    except Exception:return response({"error":"Could not create keys"},500)
