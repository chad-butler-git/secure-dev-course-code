# OWASP Top 10:2025 A03 Software Supply Chain Failures
# fixed version, companion language.
# Python (pip). Rules 1 and 2 together: install exactly what's
# pinned, wheels only.
# Snippet, not a complete program.

pip install --require-hashes --only-binary :all: -r requirements.txt

# uv equivalent
uv pip install --require-hashes --only-binary :all: -r requirements.txt

# When a package has no wheel and you've reviewed its source,
# allow that one package by name and leave the rest wheels-only.
pip install --require-hashes --only-binary :all: \
    --no-binary <reviewed-package> -r requirements.txt
