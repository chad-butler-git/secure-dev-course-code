#!/usr/bin/env bash
# OWASP Top 10:2025 A09 Security Logging and Alerting Failures
# commands from "Find it in your code".
# Run only against code and systems you are allowed to test.

# secrets in your log statements
grep -rniE 'log.*(pass|token|secret|card)' .
# secrets that already reached real logs
gitleaks dir ./logs
