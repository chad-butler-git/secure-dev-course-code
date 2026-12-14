#!/usr/bin/env bash
# OWASP Top 10:2025 A08 Software or Data Integrity Failures
# commands from "Find it in your code".
# Run only against code and systems you are allowed to test.

# Script tags with no integrity hash
grep -rn '<script src=' templates/ \
  | grep -v integrity

# Actions not pinned to a full commit SHA
grep -rn 'uses:' .github/workflows/ \
  | grep -vE '@[0-9a-f]{40}'
