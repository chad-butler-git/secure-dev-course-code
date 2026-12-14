// OWASP Top 10:2025 A09 Security Logging and Alerting Failures
// VULNERABLE, shown on screen. For training only; do not copy into real code.
// Snippet, not a complete program.

func login(w http.ResponseWriter, r *http.Request) {
    u := r.FormValue("user")
    p := r.FormValue("pass")
    if !auth.Check(u, p) {
        log.Printf("bad login %s %s", u, p)
        http.Error(w, "invalid login", 401)
        return
    }
    startSession(w, u) // success: nothing logged
}
