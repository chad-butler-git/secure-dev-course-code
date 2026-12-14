#!/usr/bin/env bash
# OWASP Top 10:2025 A04 Cryptographic Failures
# commands from "Find it in your code".
# Run only against code and systems you are allowed to test.

# weak hashes, hardcoded credentials
gosec ./...
# keys and tokens sitting in files
gitleaks dir .
# fast hashes on passwords: gosec won't flag SHA-256 here.
# Turn on GitHub code scanning (CodeQL); its
# go/weak-sensitive-data-hashing check follows the password
# into the hash.
