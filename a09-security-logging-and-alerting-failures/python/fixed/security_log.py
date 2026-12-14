# OWASP Top 10:2025 A09 Security Logging and Alerting Failures
# fixed version, companion language.
# Python (structlog). Structured events, with a processor that drops sensitive keys

def drop_secrets(_, __, event):
    for key in ("password", "token", "card_number"):
        event.pop(key, None)
    return event

structlog.configure(processors=[drop_secrets,
                                structlog.processors.JSONRenderer()])
log.warning("auth.login.failure", user=username, ip=client_ip)
