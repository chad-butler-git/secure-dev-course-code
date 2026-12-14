// OWASP Top 10:2025 A04 Cryptographic Failures
// VULNERABLE, shown on screen. For training only; do not copy into real code.
// Snippet, not a complete program.

func HashPassword(pw string) string {
    sum := sha256.Sum256([]byte(pw))
    return hex.EncodeToString(sum[:])
}
