// OWASP Top 10:2025 A05 Injection
// fixed version, shown on screen.
// Snippet, not a complete program.

String query = "SELECT id, total, status FROM orders "
        + "WHERE customer_id = ?";
try (var stmt = conn.prepareStatement(query)) {
    stmt.setString(1, customerId);
    try (var rs = stmt.executeQuery()) {
        // process rows
    }
}
