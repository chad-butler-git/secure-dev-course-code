// OWASP Top 10:2025 A04 Cryptographic Failures
// fixed version, companion language.
// Java (Spring Security). `DelegatingPasswordEncoder` prefixes each hash with its algorithm id, so old and new hashes coexist and `upgradeEncoding` tell

PasswordEncoder encoder =
    PasswordEncoderFactories.createDelegatingPasswordEncoder();
String stored = encoder.encode(password);   // "{bcrypt}$2a$10$..."
boolean ok = encoder.matches(attempt, stored);
