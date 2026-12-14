# A05:2025 Injection

Code from the A05 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A05_2025-Injection/

On screen in the video: Java (JDBC). The other languages carry the same fix.

| File | What it is |
|---|---|
| [`java/vulnerable/OrderRepository.java`](java/vulnerable/OrderRepository.java) | VULNERABLE. SQL built by string concatenation |
| [`attack/payload.txt`](attack/payload.txt) | The payload from the module |
| [`attack/resulting-query.sql`](attack/resulting-query.sql) | The query the payload produces |
| [`java/fixed/OrderRepository.java`](java/fixed/OrderRepository.java) | Prepared statement |
| [`web/fixed/review.html`](web/fixed/review.html) | XSS: escaped `th:text` next to unescaped `th:utext` (the unescaped line is the vulnerable one) |
| [`java/fixed/SortAllowlist.java`](java/fixed/SortAllowlist.java) | Allowlist for ORDER BY columns |
| [`python/fixed/orders.py`](python/fixed/orders.py) | Fixed version. Python (psycopg) |
| [`go/fixed/orders.go`](go/fixed/orders.go) | Fixed version. Go (database/sql, Postgres) |
| [`javascript/fixed/orders.js`](javascript/fixed/orders.js) | Fixed version. JavaScript (node-postgres) |
