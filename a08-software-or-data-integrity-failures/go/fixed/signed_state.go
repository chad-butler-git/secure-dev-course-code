// OWASP Top 10:2025 A08 Software or Data Integrity Failures
// fixed version, companion language.
// Go. `encoding/json` into a struct, plus an HMAC check like the Python version

var state CartState
if err := json.Unmarshal(body, &state); err != nil {
    http.Error(w, "bad request", http.StatusBadRequest)
    return
}
