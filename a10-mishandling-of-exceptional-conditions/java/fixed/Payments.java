// OWASP Top 10:2025 A10 Mishandling of Exceptional Conditions
// fixed version, companion language.
// Java. Catch the specific failure; anything else propagates to the global handler

try {
    risk = fraudClient.score(payment, Duration.ofSeconds(2));
} catch (FraudServiceException | TimeoutException e) {
    log.error("fraud check unavailable paymentId={}", payment.id());
    return holdForReview(payment);
}
