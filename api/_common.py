
import os, json, time, hmac, hashlib, base64, secrets, string
from functools import lru_cache
from firebase_admin import credentials, initialize_app, db, get_app
from fastapi.responses import JSONResponse

def response(data, status=200):
    return JSONResponse(data, status_code=status, headers={"Cache-Control":"no-store"})

@lru_cache(maxsize=1)
def firebase_ref():
    raw=os.environ.get("FIREBASE_SERVICE_ACCOUNT_JSON","")
    url=os.environ.get("FIREBASE_DATABASE_URL","")
    if not raw or not url: raise RuntimeError("Firebase server credentials are not configured")
    try: app=get_app()
    except ValueError: app=initialize_app(credentials.Certificate(json.loads(raw)),{"databaseURL":url})
    return db.reference("licenses",app=app)

def b64(data): return base64.urlsafe_b64encode(data).rstrip(b"=").decode()
def make_token(username):
    secret=os.environ.get("AUTH_SECRET","")
    if len(secret)<32: raise RuntimeError("AUTH_SECRET must be at least 32 characters")
    payload=b64(json.dumps({"u":username,"exp":int(time.time())+28800}).encode())
    sig=b64(hmac.new(secret.encode(),payload.encode(),hashlib.sha256).digest())
    return payload+"."+sig
def verify_token(auth):
    if not auth.startswith("Bearer "): return False
    try:
        payload,sig=auth[7:].split(".",1); secret=os.environ["AUTH_SECRET"].encode()
        expected=b64(hmac.new(secret,payload.encode(),hashlib.sha256).digest())
        if not hmac.compare_digest(sig,expected): return False
        obj=json.loads(base64.urlsafe_b64decode(payload+"="*(-len(payload)%4)))
        return obj.get("u")==os.environ.get("ADMIN_USERNAME") and obj.get("exp",0)>time.time()
    except Exception: return False
def generate_key():
    alphabet=string.ascii_uppercase+string.digits
    raw=''.join(secrets.choice(alphabet) for _ in range(20))
    return '-'.join(raw[i:i+5] for i in range(0,20,5))
def now_ms(): return int(time.time()*1000)
