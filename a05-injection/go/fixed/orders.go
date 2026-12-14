// OWASP Top 10:2025 A05 Injection
// fixed version, companion language.
// Go (database/sql, Postgres)

rows, err := db.QueryContext(ctx,
    "SELECT id, total, status FROM orders WHERE customer_id = $1", customerID)
