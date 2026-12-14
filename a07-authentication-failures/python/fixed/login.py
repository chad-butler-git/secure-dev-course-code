# OWASP Top 10:2025 A07 Authentication Failures
# fixed version, companion language.
# Python (Flask). Clear the pre-login session before logging the user in

session.clear()                    # drop anything set before login
session["mfa_pending_for"] = user.id
return redirect(url_for("mfa"))
