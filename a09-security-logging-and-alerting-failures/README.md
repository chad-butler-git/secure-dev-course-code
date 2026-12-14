# A09:2025 Security Logging and Alerting Failures

Code from the A09 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A09_2025-Security_Logging_and_Alerting_Failures/

On screen in the video: Go. The other languages carry the same fix.

| File | What it is |
|---|---|
| [`go/vulnerable/login.go`](go/vulnerable/login.go) | VULNERABLE. Logs the password on failure, nothing on success |
| [`go/fixed/login.go`](go/fixed/login.go) | Structured security events for every login |
| [`go/fixed/secrets.go`](go/fixed/secrets.go) | A password type that redacts itself in logs |
| [`find-it.sh`](find-it.sh) | Commands from "Find it in your code" |
| [`python/fixed/security_log.py`](python/fixed/security_log.py) | Fixed version. Python (structlog). Structured events, with a processor that drops sensitive keys |
| [`java/fixed/SecurityLog.java`](java/fixed/SecurityLog.java) | Fixed version. Java (SLF4J with Logback's JSON encoder). Key-value events; never pass the password |
| [`javascript/fixed/security-log.js`](javascript/fixed/security-log.js) | Fixed version. JavaScript (pino). Built-in redaction by path |
