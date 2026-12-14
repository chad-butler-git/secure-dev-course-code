// OWASP Top 10:2025 A10 Mishandling of Exceptional Conditions
// fixed version, companion language.
// JavaScript (Express). One error handler, generic response, details only in the log

app.use((err, req, res, next) => {
  log.error({ err, path: req.path }, "unhandled error");
  res.status(500).json({ error: "internal error" });
});
