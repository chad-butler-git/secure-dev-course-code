# OWASP Top 10:2025 A04 Cryptographic Failures
# fixed version, companion language.
# Python (argon2-cffi). `PasswordHasher` salts, encodes the parameters into the hash string, and tells you when to rehash

from argon2 import PasswordHasher

ph = PasswordHasher()                   # Argon2id by default
stored = ph.hash(password)
ph.verify(stored, attempt)              # raises VerifyMismatchError on failure
if ph.check_needs_rehash(stored):
    stored = ph.hash(attempt)           # upgrade on login
