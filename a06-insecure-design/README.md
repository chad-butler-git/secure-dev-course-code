# A06:2025 Insecure Design

Code from the A06 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A06_2025-Insecure_Design/

On screen in the video: Python (FastAPI). The other languages carry the same fix.

| File | What it is |
|---|---|
| [`python/vulnerable/reset.py`](python/vulnerable/reset.py) | VULNERABLE. A 404 tells an attacker whether the account exists |
| [`python/fixed/reset.py`](python/fixed/reset.py) | Same answer either way, rate limited, email sent in the background |
| [`find-it.sh`](find-it.sh) | Commands from "Find it in your code" |
| [`java/fixed/PasswordReset.java`](java/fixed/PasswordReset.java) | Fixed version. Java (Spring Boot). Same response either way; email sent asynchronously |
| [`go/fixed/password_reset.go`](go/fixed/password_reset.go) | Fixed version. Go (net/http, golang.org/x/time/rate). A limiter per client; production code keys by IP and by email |
| [`javascript/fixed/password-reset.js`](javascript/fixed/password-reset.js) | Fixed version. JavaScript (Express, express-rate-limit) |
