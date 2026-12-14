// OWASP Top 10:2025 A01 Broken Access Control
// fixed version, companion language.
// Java (Spring Data)

Order order = orders.findByIdAndOwnerId(orderId, user.getId())
        .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND));
