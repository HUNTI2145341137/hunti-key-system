REXMODE LICENSE PANEL — Vercel + Firebase

IMPORTANT:
- This starter expects a Firebase SERVICE ACCOUNT JSON, not google-services.json.
- The previously supplied google-services.json is Android client configuration. It is NOT a server private key and is intentionally not bundled.
- Never paste service-account JSON into HTML, APK, GitHub public repo, or chat.
- This code permits one license key on multiple devices (no HWID restriction).

1) Firebase setup
   - Firebase Console > Project settings > Service accounts > Generate new private key.
   - Keep the downloaded JSON private.
   - Realtime Database > Rules: deny direct public reads/writes. The server uses Admin SDK credentials.
   - Copy your Realtime Database URL.

2) Deploy
   - Upload this ZIP to a private GitHub repository, then import it in Vercel.
   - Framework preset: Other.
   - Add these Environment Variables in Vercel:
     ADMIN_USERNAME = your chosen admin username
     ADMIN_PASSWORD = a long unique password
     AUTH_SECRET = a random secret with at least 32 characters
     FIREBASE_DATABASE_URL = your Realtime Database URL
     FIREBASE_SERVICE_ACCOUNT_JSON = the ENTIRE service-account JSON on one line
   - Redeploy after adding variables.

3) URLs
   Admin: https://YOUR-PROJECT.vercel.app/admin/
   Verify API: https://YOUR-PROJECT.vercel.app/api/client/auth?key=YOUR_KEY
   Admin login: POST /api/admin/login
   Admin keys: GET/POST /api/admin/keys (Bearer token)
   Admin stats: GET /api/admin/stats (Bearer token)
   Admin key update/delete: PATCH/DELETE /api/admin/key?key=KEY (Bearer token)

4) Existing APK compatibility
   The verify endpoint accepts GET ?key=... and returns:
   success, killed, banned, message, expires
   expires is Unix time in milliseconds; 0 means permanent.
   The shown Smali code does not send HWID to the server, so multiple-device use is allowed.

5) Default login
   There is NO hardcoded default login. You create the username/password in Vercel Environment Variables.
   This avoids shipping a shared master password in source code.

6) Test
   First create a key from the admin panel. Then open:
   /api/client/auth?key=THE_CREATED_KEY
   It should return success=true while the key is active and not expired.
