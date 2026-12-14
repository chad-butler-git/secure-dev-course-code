// OWASP Top 10:2025 A06 Insecure Design
// fixed version, companion language.
// Go (net/http, golang.org/x/time/rate). A limiter per client; production code keys by IP and by email

if !limiterFor(clientIP(r)).Allow() {
    http.Error(w, "too many requests", http.StatusTooManyRequests)
    return
}
if u, ok := users.ByEmail(r.FormValue("email")); ok {
    go sendReset(u)
}
fmt.Fprint(w, "If that email has an account, we sent a reset link.")
