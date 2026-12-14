#!/usr/bin/env bash
# OWASP Top 10:2025 A06 Insecure Design
# commands from "Find it in your code".
# Run only against code and systems you are allowed to test.

# 1. Does the answer change?
curl -s --json '{"email":"you@yourco.com"}' $URL
curl -s --json '{"email":"nobody@yourco.com"}' $URL
# 2. Does it ever say no?
for i in $(seq 30); do
  curl -s -o /dev/null -w '%{http_code}\n' \
    --json '{"email":"a@b.co"}' $URL
done | sort | uniq -c
