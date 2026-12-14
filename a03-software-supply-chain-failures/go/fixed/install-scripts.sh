# OWASP Top 10:2025 A03 Software Supply Chain Failures
# fixed version, companion language.
# Go (modules). Rule 2: no install scripts by default.
# Snippet, not a complete program.

# Nothing to turn off. Go was designed so that fetching and
# building a module never runs its code:
# https://go.dev/blog/supply-chain
go mod download
go build ./...

# The catch: a dependency's code does run when your code runs,
# and that includes your tests. Run go test in CI without
# production credentials in the environment.
go test ./...
