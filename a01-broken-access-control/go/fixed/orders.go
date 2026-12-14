// OWASP Top 10:2025 A01 Broken Access Control
// fixed version, companion language.
// Go (database/sql, Postgres)

err := db.QueryRowContext(ctx,
    "SELECT id, total, status FROM orders WHERE id = $1 AND owner_id = $2",
    orderID, user.ID).Scan(&o.ID, &o.Total, &o.Status)
if errors.Is(err, sql.ErrNoRows) {
    http.NotFound(w, r)
    return
}
