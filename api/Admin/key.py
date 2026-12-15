
from fastapi import FastAPI,Request
from api._common import firebase_ref,response,verify_token,now_ms
app=FastAPI()
@app.patch("/")
async def update_key(request:Request):
    if not verify_token(request.headers.get("authorization","")):return response({"error":"Unauthorized"},401)
    key=(request.query_params.get("key") or "").strip()
    if not key:return response({"error":"Key required"},400)
    try:
        data=await request.json(); patch={k:data[k] for k in ("active","banned","expires") if k in data}
        if not patch:return response({"error":"No supported fields"},400)
        if "expires" in patch and int(patch["expires"])<0:return response({"error":"Invalid expiry"},400)
        patch["updatedAt"]=now_ms();firebase_ref().child(key).update(patch);return response({"success":True})
    except Exception:return response({"error":"Update failed"},500)
@app.delete("/")
async def delete_key(request:Request):
    if not verify_token(request.headers.get("authorization","")):return response({"error":"Unauthorized"},401)
    key=(request.query_params.get("key") or "").strip()
    if not key:return response({"error":"Key required"},400)
    try:firebase_ref().child(key).delete();return response({"success":True})
    except Exception:return response({"error":"Delete failed"},500)
