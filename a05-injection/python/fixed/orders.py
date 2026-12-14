# OWASP Top 10:2025 A05 Injection
# fixed version, companion language.
# Python (psycopg)

cursor.execute(
    "SELECT id, total, status FROM orders WHERE customer_id = %s",
    (customer_id,),
)
