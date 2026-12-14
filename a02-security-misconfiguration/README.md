# A02:2025 Security Misconfiguration

Code from the A02 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A02_2025-Security_Misconfiguration/

On screen in the video: Java (Spring Boot). The other languages carry the same fix.

| File | What it is |
|---|---|
| [`java/vulnerable/application.properties`](java/vulnerable/application.properties) | VULNERABLE. Every Actuator endpoint exposed |
| [`java/fixed/application.properties`](java/fixed/application.properties) | Expose health only |
| [`java/fixed/ActuatorSecurity.java`](java/fixed/ActuatorSecurity.java) | Health public; every other Actuator endpoint needs the OPS role |
| [`python/fixed/config.py`](python/fixed/config.py) | Fixed version. Python (Flask). The Werkzeug debugger "allows the execution of arbitrary code" and "must never be used on production machines" |
| [`go/fixed/config.go`](go/fixed/config.go) | Fixed version. Go (net/http/pprof). Importing the package registers its handlers on `http.DefaultServeMux`, so keep the public server on its own mux and serve pprof  |
| [`javascript/fixed/config.js`](javascript/fixed/config.js) | Fixed version. JavaScript (Express). The built-in error handler writes the stack trace to the client unless `NODE_ENV` is `production` |
