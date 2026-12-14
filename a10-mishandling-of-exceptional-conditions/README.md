# A10:2025 Mishandling of Exceptional Conditions

Code from the A10 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/

On screen in the video: Python. The other languages carry the same fix.

| File | What it is |
|---|---|
| [`python/vulnerable/payments.py`](python/vulnerable/payments.py) | VULNERABLE. Fraud check that fails open |
| [`python/fixed/payments.py`](python/fixed/payments.py) | Specific exceptions; hold for review on failure |
| [`python/fixed/transfers.py`](python/fixed/transfers.py) | Roll back the whole transaction |
| [`find-it.sh`](find-it.sh) | Commands from "Find it in your code" |
| [`java/fixed/Payments.java`](java/fixed/Payments.java) | Fixed version. Java. Catch the specific failure; anything else propagates to the global handler |
| [`go/fixed/payments.go`](go/fixed/payments.go) | Fixed version. Go. Errors are values, so failing open is usually an ignored `err` |
| [`javascript/fixed/payments.js`](javascript/fixed/payments.js) | Fixed version. JavaScript (Express). One error handler, generic response, details only in the log |
