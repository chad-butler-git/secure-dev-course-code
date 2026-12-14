// OWASP Top 10:2025 A04 Cryptographic Failures
// fixed version, companion language.
// Go, verifying the C4 hash. Recompute with the stored salt and compare in constant time

func CheckPassword(pw string, salt, want []byte) bool {
    got := argon2.IDKey([]byte(pw), salt, 2, 19*1024, 1, 32)
    return subtle.ConstantTimeCompare(got, want) == 1
}
