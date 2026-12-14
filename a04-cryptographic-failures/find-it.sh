#!/usr/bin/env bash
# OWASP Top 10:2025 A04 Cryptographic Failures
# commands from "Find it in your code".
# Run only against code and systems you are allowed to test.

# weak hashes, hardcoded credentials
gosec ./...
# keys and tokens sitting in files
gitleaks dir .
# fast hashes: check each hit by hand
grep -rnE 'sha256|sha1|md5' --include=*.go .
