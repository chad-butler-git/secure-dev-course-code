// OWASP Top 10:2025 A07 Authentication Failures
// fixed version, shown on screen.
// Snippet, not a complete program.

const loginLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 10,
});
app.post("/login", loginLimiter, login);
