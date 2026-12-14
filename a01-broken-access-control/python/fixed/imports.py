# OWASP Top 10:2025 A01 Broken Access Control
# fixed version, shown on screen.
# Snippet, not a complete program.

ALLOWED_HOSTS = {"images.example.com"}

@app.post("/import")
def import_image(url: str):
    host = urlsplit(url).hostname
    if host not in ALLOWED_HOSTS:
        raise HTTPException(status_code=400)
    return httpx.get(url, follow_redirects=False)
