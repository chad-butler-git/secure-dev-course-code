// OWASP Top 10:2025 A07 Authentication Failures
// fixed version, not shown on screen.
// Snippet, not a complete program. Uses the argon2 package.
//
// The on-screen login returns the same message for a wrong email and a
// wrong password, but a wrong email comes back faster: it never runs the
// slow password hash. That timing difference tells an attacker which
// emails have accounts. Here, a missing account still runs a full verify
// against a dummy hash, so both cases take about the same time.

const crypto = require("node:crypto");
const argon2 = require("argon2");

// Hash of a random value, made once at startup. Nobody knows the password.
const dummyHash = argon2.hash(crypto.randomUUID());

async function login(req, res, next) {
  const { email, password } = req.body;
  const user = await users.findByEmail(email);
  const hash = user ? user.passwordHash : await dummyHash;
  const ok = await argon2.verify(hash, password);
  if (!user || !ok) {
    return res.status(401).send("Invalid login");
  }
  req.session.regenerate((err) => {
    if (err) return next(err);
    req.session.mfaPendingFor = user.id;
    res.redirect("/login/mfa");
  });
}
