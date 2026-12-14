// OWASP Top 10:2025 A07 Authentication Failures
// fixed version, companion language.
// Java (Spring Security). Session fixation protection is on by default; keep it explicit so nobody turns it off

http.sessionManagement(s -> s
    .sessionFixation(f -> f.changeSessionId()));
