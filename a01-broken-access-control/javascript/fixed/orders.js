// OWASP Top 10:2025 A01 Broken Access Control
// fixed version, companion language.
// JavaScript (Express, node-postgres)

const { rows } = await pool.query(
  "SELECT id, total, status FROM orders WHERE id = $1 AND owner_id = $2",
  [req.params.orderId, req.user.id]
);
if (rows.length === 0) return res.sendStatus(404);
