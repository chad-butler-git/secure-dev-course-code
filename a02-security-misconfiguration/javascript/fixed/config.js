// OWASP Top 10:2025 A02 Security Misconfiguration
// fixed version, companion language.
// JavaScript (Express). The built-in error handler writes the stack trace to the client unless `NODE_ENV` is `production`

// Start with NODE_ENV=production in every deployed environment.
app.use((err, req, res, next) => {
  console.error(err);
  res.status(500).json({ error: "internal error" });
});
