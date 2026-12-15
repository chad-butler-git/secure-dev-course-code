# A07:2025 Authentication Failures

Code from the A07 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A07_2025-Authentication_Failures/

On screen in the video: JavaScript (Express). The other languages carry the same fix.

| File | What it is |
|---|---|
| [`javascript/vulnerable/login.js`](javascript/vulnerable/login.js) | VULNERABLE. Keeps the pre-login session ID, no rate limit |
| [`javascript/fixed/login.js`](javascript/fixed/login.js) | Regenerates the session at login |
| [`javascript/fixed/rate-limit.js`](javascript/fixed/rate-limit.js) | Login rate limit |
| [`javascript/fixed/login-timing.js`](javascript/fixed/login-timing.js) | Not on screen. Same as `login.js`, plus a dummy hash check so a wrong email takes as long as a wrong password |
| [`python/fixed/login.py`](python/fixed/login.py) | Fixed version. Python (Flask). Clear the pre-login session before logging the user in |
| [`java/fixed/Login.java`](java/fixed/Login.java) | Fixed version. Java (Spring Security). Session fixation protection is on by default; keep it explicit so nobody turns it off |
| [`go/fixed/login.go`](go/fixed/login.go) | Fixed version. Go (alexedwards/scs) |
