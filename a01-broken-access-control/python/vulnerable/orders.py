# OWASP Top 10:2025 A01 Broken Access Control
# VULNERABLE, shown on screen. For training only; do not copy into real code.
# Snippet, not a complete program.

@app.get("/orders/{order_id}")
def get_order(
    order_id: int,
    user: User = Depends(current_user),
):
    return db.get(Order, order_id)
