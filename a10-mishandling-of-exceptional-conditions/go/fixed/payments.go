// OWASP Top 10:2025 A10 Mishandling of Exceptional Conditions
// fixed version, companion language.
// Go. Errors are values, so failing open is usually an ignored `err`

risk, err := fraud.Score(ctx, payment)
if err != nil {
    slog.Error("fraud check unavailable", "payment_id", payment.ID, "err", err)
    return holdForReview(payment)
}
