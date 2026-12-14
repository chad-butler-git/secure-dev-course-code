// OWASP Top 10:2025 A02 Security Misconfiguration
// fixed version, companion language.
// Go (net/http/pprof). Importing the package registers its handlers on `http.DefaultServeMux`, so keep the public server on its own mux and serve pprof

import _ "net/http/pprof" // registers on DefaultServeMux

func main() {
    go http.ListenAndServe("127.0.0.1:6060", nil) // pprof, local only
    public := http.NewServeMux()
    public.HandleFunc("/orders", ordersHandler)
    http.ListenAndServe(":8080", public)
}
