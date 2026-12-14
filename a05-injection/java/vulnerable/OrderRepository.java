// OWASP Top 10:2025 A05 Injection
// VULNERABLE, shown on screen. For training only; do not copy into real code.
// Snippet, not a complete program.

String query = "SELECT id, total, status FROM orders "
        + "WHERE customer_id = '" + customerId + "'";
Statement stmt = conn.createStatement();
ResultSet rs = stmt.executeQuery(query);
