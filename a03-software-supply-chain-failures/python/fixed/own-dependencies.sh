# OWASP Top 10:2025 A03 Software Supply Chain Failures
# fixed version, companion language.
# Python (pip). Rule 3: own every dependency.
# Snippet, not a complete program.

# Copy the reviewed versions into a folder you control and commit
# it, or upload it to your internal package index.
pip download --require-hashes --only-binary :all: \
    -r requirements.txt -d wheelhouse/

# Build from your copy only. Nothing comes from the public index.
pip install --no-index --find-links wheelhouse/ \
    --require-hashes -r requirements.txt

# With an internal index instead of a folder:
# pip install --index-url https://<your-internal-index>/simple \
#     --require-hashes -r requirements.txt
