# OWASP Top 10:2025 A01 Broken Access Control
# fixed version, shown on screen.
# Snippet, not a complete program.

response.set_cookie(
    "session", token,
    httponly=True,
    secure=True,
    samesite="lax",
)
