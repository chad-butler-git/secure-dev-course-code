# OWASP Top 10:2025 A08 Software or Data Integrity Failures
# fixed version, companion language.
# Generate the SRI hash for a file you serve

openssl dgst -sha384 -binary chat.js | openssl base64 -A
