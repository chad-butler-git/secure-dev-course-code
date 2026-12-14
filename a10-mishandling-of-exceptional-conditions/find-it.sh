#!/usr/bin/env bash
# OWASP Top 10:2025 A10 Mishandling of Exceptional Conditions
# commands from "Find it in your code".
# Run only against code and systems you are allowed to test.

# blind excepts, try/except/pass
ruff check --select BLE001,S110 .
# same idea, Bandit's rules
bandit -r . -t B110,B112
