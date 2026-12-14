# A04:2025 Cryptographic Failures

Code from the A04 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/

On screen in the video: Go. The other languages carry the same fix.

| File | What it is |
|---|---|
| [`go/vulnerable/password.go`](go/vulnerable/password.go) | VULNERABLE. Fast, unsalted password hash |
| [`go/fixed/password.go`](go/fixed/password.go) | Argon2id with a random salt |
| [`find-it.sh`](find-it.sh) | Commands from "Find it in your code" |
| [`python/fixed/password.py`](python/fixed/password.py) | Fixed version. Python (argon2-cffi). `PasswordHasher` salts, encodes the parameters into the hash string, and tells you when to rehash |
| [`java/fixed/Password.java`](java/fixed/Password.java) | Fixed version. Java (Spring Security). `DelegatingPasswordEncoder` prefixes each hash with its algorithm id, so old and new hashes coexist and `upgradeEncoding` tell |
| [`javascript/fixed/password.js`](javascript/fixed/password.js) | Fixed version. JavaScript (Node, argon2 package) |
| [`go/fixed/check_password.go`](go/fixed/check_password.go) | Verify with the stored salt, in constant time |
