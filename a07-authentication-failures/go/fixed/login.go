// OWASP Top 10:2025 A07 Authentication Failures
// fixed version, companion language.
// Go (alexedwards/scs)

if err := sessionManager.RenewToken(r.Context()); err != nil {
    http.Error(w, "internal error", http.StatusInternalServerError)
    return
}
sessionManager.Put(r.Context(), "mfaPendingFor", user.ID)
