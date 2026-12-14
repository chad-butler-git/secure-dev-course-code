// OWASP Top 10:2025 A06 Insecure Design
// fixed version, companion language.
// Java (Spring Boot). Same response either way; email sent asynchronously

@PostMapping("/password-reset")
public Map<String, String> reset(@RequestBody ResetRequest body) {
    users.findByEmail(body.email()).ifPresent(mailer::sendResetAsync);
    return Map.of("status",
        "If that email has an account, we sent a reset link.");
}
