# A01:2025 Broken Access Control

Code from the A01 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/

On screen in the video: Python (FastAPI). The other languages carry the same fix.

| File | What it is |
|---|---|
| [`python/vulnerable/orders.py`](python/vulnerable/orders.py) | VULNERABLE. Returns any order by ID (IDOR) |
| [`python/fixed/orders.py`](python/fixed/orders.py) | Ownership check; 404 when the order isn't the caller's |
| [`python/fixed/router.py`](python/fixed/router.py) | Deny by default: the auth dependency sits on the router |
| [`python/fixed/auth.py`](python/fixed/auth.py) | Session cookie with HttpOnly, Secure, and SameSite=Lax (CSRF) |
| [`python/fixed/imports.py`](python/fixed/imports.py) | SSRF: host allowlist, redirects off |
| [`java/fixed/Orders.java`](java/fixed/Orders.java) | Fixed version. Java (Spring Data) |
| [`go/fixed/orders.go`](go/fixed/orders.go) | Fixed version. Go (database/sql, Postgres) |
| [`javascript/fixed/orders.js`](javascript/fixed/orders.js) | Fixed version. JavaScript (Express, node-postgres) |

## CSRF protection by framework

The module's CSRF pickup shows the session cookie with `SameSite=Lax`. That's defense in depth. The primary defense is a CSRF token on every request that changes data, and never changing data on a GET.

- **Spring Security** and **Django** turn CSRF protection on by default. Leave it on.
- **FastAPI, Flask, Express, and Go's `net/http`** don't ship CSRF tokens in the core framework. Add a maintained CSRF middleware for your framework, and check that it's still maintained before you adopt it.

See the [OWASP Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html).
