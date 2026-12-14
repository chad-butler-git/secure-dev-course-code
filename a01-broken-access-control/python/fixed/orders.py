# OWASP Top 10:2025 A01 Broken Access Control
# fixed version, shown on screen.
# Snippet, not a complete program.

@app.get("/orders/{order_id}")
def get_order(
    order_id: int,
    user: User = Depends(current_user),
):
    order = db.get(Order, order_id)
    if order is None or order.owner_id != user.id:
        raise HTTPException(status_code=404)
    return order
