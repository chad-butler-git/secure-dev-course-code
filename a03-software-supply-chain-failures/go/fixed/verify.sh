# OWASP Top 10:2025 A03 Software Supply Chain Failures
# fixed version, companion language.
# Go (modules). `go.sum` records a checksum for every module version, and the checksum database catches a version that changes after publication

go mod verify
GOFLAGS=-mod=readonly go build ./...
