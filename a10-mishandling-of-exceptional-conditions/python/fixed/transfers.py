# OWASP Top 10:2025 A10 Mishandling of Exceptional Conditions
# fixed version, shown on screen.
# Snippet, not a complete program.

with db.transaction():
    debit(from_account, amount)
    credit(to_account, amount)
# An exception in either line rolls back both.
