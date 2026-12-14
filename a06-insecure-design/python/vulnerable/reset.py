# OWASP Top 10:2025 A06 Insecure Design
# VULNERABLE, shown on screen. For training only; do not copy into real code.
# Snippet, not a complete program.

@app.post("/password-reset")
def request_reset(body: ResetRequest):
    user = db.find_user_by_email(body.email)
    if user is None:
        raise HTTPException(
            404, "No account for that email")
    send_reset_email(user)
    return {"status": "sent"}
