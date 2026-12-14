// OWASP Top 10:2025 A09 Security Logging and Alerting Failures
// fixed version, shown on screen.
// Snippet, not a complete program.

var secLog = slog.New(
    slog.NewJSONHandler(os.Stdout, nil))

if !auth.Check(u, p) {
    secLog.Warn("auth.login.failure",
        "user", u, "ip", clientIP(r))
    http.Error(w, "invalid login", 401)
    return
}
secLog.Info("auth.login.success",
    "user", u, "ip", clientIP(r))
