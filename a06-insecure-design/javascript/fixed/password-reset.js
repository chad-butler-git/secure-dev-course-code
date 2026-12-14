// OWASP Top 10:2025 A06 Insecure Design
// fixed version, companion language.
// JavaScript (Express, express-rate-limit)

const resetLimiter = rateLimit({ windowMs: 60_000, limit: 5 });

app.post("/password-reset", resetLimiter, async (req, res) => {
  const user = await users.findByEmail(req.body.email);
  if (user) queue.add("send-reset", { userId: user.id });
  res.json({ status: "If that email has an account, we sent a reset link." });
});
