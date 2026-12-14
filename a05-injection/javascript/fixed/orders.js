// OWASP Top 10:2025 A05 Injection
// fixed version, companion language.
// JavaScript (node-postgres)

const { rows } = await pool.query(
  "SELECT id, total, status FROM orders WHERE customer_id = $1",
  [customerId]
);
