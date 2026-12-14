// OWASP Top 10:2025 A04 Cryptographic Failures
// fixed version, shown on screen.
// Snippet, not a complete program.

func HashPassword(pw string) ([]byte, []byte, error) {
    salt := make([]byte, 16)
    if _, err := rand.Read(salt); err != nil {
        return nil, nil, err
    }
    key := argon2.IDKey([]byte(pw), salt,
        2, 19*1024, 1, 32) // OWASP minimum
    return salt, key, nil
}
