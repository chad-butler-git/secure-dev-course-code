# OWASP Top 10:2025 A03 Software Supply Chain Failures
# fixed version, companion language.
# Go (modules). Rule 3: own every dependency.
# Snippet, not a complete program.

# Copy every dependency's source into vendor/ and commit it.
# Upgrades then show up as a reviewable diff in a pull request.
go mod vendor

# Build from vendor/ only. When vendor/ exists and go.mod says
# go 1.14 or later, this is already the default; the flag makes
# it explicit in CI.
go build -mod=vendor ./...

# Or fetch through your internal module proxy instead:
# GOPROXY=https://<your-internal-proxy> GOFLAGS=-mod=readonly go build ./...
