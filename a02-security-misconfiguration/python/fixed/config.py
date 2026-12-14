# OWASP Top 10:2025 A02 Security Misconfiguration
# fixed version, companion language.
# Python (Flask). The Werkzeug debugger "allows the execution of arbitrary code" and "must never be used on production machines"

# Never app.run(debug=True) in production.
app.config["DEBUG"] = os.environ.get("FLASK_DEBUG") == "1"
