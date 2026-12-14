// OWASP Top 10:2025 A09 Security Logging and Alerting Failures
// fixed version, companion language.
// JavaScript (pino). Built-in redaction by path

const log = pino({ redact: ["req.body.password", "req.headers.authorization"] });
log.warn({ event: "auth.login.failure", user: email, ip: req.ip });
