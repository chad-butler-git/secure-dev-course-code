// OWASP Top 10:2025 A09 Security Logging and Alerting Failures
// fixed version, shown on screen.
// Snippet, not a complete program.

type Password string

func (Password) LogValue() slog.Value {
    return slog.StringValue("REDACTED")
}
