// OWASP Top 10:2025 A09 Security Logging and Alerting Failures
// fixed version, companion language.
// Java (SLF4J with Logback's JSON encoder). Key-value events; never pass the password

log.atWarn()
   .setMessage("auth.login.failure")
   .addKeyValue("user", username)
   .addKeyValue("ip", clientIp)
   .log();
