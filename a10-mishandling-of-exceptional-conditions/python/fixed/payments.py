# OWASP Top 10:2025 A10 Mishandling of Exceptional Conditions
# fixed version, shown on screen.
# Snippet, not a complete program.

def approve_payment(payment):
    try:
        risk = fraud_api.score(payment, timeout=2)
    except (FraudAPIError, TimeoutError):
        log.error("fraud check unavailable",
                  extra={"payment_id": payment.id})
        return hold_for_review(payment)
    if risk > 80:
        return decline(payment)
    return charge(payment)
