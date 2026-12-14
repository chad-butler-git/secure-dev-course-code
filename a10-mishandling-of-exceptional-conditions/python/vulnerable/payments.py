# OWASP Top 10:2025 A10 Mishandling of Exceptional Conditions
# VULNERABLE, shown on screen. For training only; do not copy into real code.
# Snippet, not a complete program.

def approve_payment(payment):
    try:
        risk = fraud_api.score(payment, timeout=2)
    except Exception:
        risk = 0  # fraud API down, don't block sales
    if risk > 80:
        return decline(payment)
    return charge(payment)
