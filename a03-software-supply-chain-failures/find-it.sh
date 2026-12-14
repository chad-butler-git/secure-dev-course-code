#!/usr/bin/env bash
# OWASP Top 10:2025 A03 Software Supply Chain Failures
# commands from "Find it in your code".
# Run only against code and systems you are allowed to test.

# everything you actually install
npm ls --all
# signed by the registry? provenance?
npm audit signatures
# known-vulnerable versions
npm audit --audit-level=high
