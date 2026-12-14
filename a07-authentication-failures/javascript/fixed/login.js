// OWASP Top 10:2025 A07 Authentication Failures
// fixed version, shown on screen.
// Snippet, not a complete program.

async function login(req, res, next) {
  const { email, password } = req.body;
  const user = await users.findByEmail(email);
  if (!user || !(await verify(user, password))) {
    return res.status(401).send("Invalid login");
  }
  req.session.regenerate((err) => {
    if (err) return next(err);
    req.session.mfaPendingFor = user.id;
    res.redirect("/login/mfa");
  });
}
