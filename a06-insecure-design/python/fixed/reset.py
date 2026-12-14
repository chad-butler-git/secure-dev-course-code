# OWASP Top 10:2025 A06 Insecure Design
# fixed version, shown on screen.
# Snippet, not a complete program.

@app.post("/password-reset")
@limiter.limit("5/minute")
def request_reset(request: Request,
                  body: ResetRequest,
                  tasks: BackgroundTasks):
    user = db.find_user_by_email(body.email)
    if user is not None:
        tasks.add_task(send_reset_email, user)
    return {"status": "If that email has an "
            "account, we sent a reset link."}
