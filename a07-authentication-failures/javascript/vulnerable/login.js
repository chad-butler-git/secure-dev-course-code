// OWASP Top 10:2025 A07 Authentication Failures
// VULNERABLE, shown on screen. For training only; do not copy into real code.
// Snippet, not a complete program.

async function login(req, res) {
  const { email, password } = req.body;
  const user = await users.findByEmail(email);
  if (!user || !(await verify(user, password))) {
    return res.status(401).send("Invalid login");
  }
  req.session.userId = user.id;
  res.redirect("/account");
}
