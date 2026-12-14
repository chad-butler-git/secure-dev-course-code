# A08:2025 Software or Data Integrity Failures

Code from the A08 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A08_2025-Software_or_Data_Integrity_Failures/

On screen in the video: HTML and GitHub Actions. The other languages carry the same fix.

| File | What it is |
|---|---|
| [`web/vulnerable/checkout.html`](web/vulnerable/checkout.html) | VULNERABLE. Payment page scripts with no integrity check |
| [`web/fixed/checkout.html`](web/fixed/checkout.html) | Subresource Integrity on the script tag |
| [`ci/fixed/ci.yml`](ci/fixed/ci.yml) | Version tag versus full commit SHA |
| [`find-it.sh`](find-it.sh) | Commands from "Find it in your code" |
| [`web/fixed/sri-hash.sh`](web/fixed/sri-hash.sh) | Generate an SRI hash for a file you serve |
| [`python/fixed/signed_state.py`](python/fixed/signed_state.py) | Fixed version. Python. Sign data you send to the client, and verify before you trust it |
| [`java/fixed/SignedState.java`](java/fixed/SignedState.java) | Fixed version. Java. Read JSON into a fixed type, never `ObjectInputStream` on request data |
| [`go/fixed/signed_state.go`](go/fixed/signed_state.go) | Fixed version. Go. `encoding/json` into a struct, plus an HMAC check like the Python version |
| [`javascript/fixed/signed-state.js`](javascript/fixed/signed-state.js) | Fixed version. JavaScript (Node). Verify before parsing |

## Notes

- The hash in `web/fixed/checkout.html` is a documentation example. Generate the real one for your file with `web/fixed/sri-hash.sh`.
- The commit SHA in `ci/fixed/ci.yml` is shortened on screen. The full SHA for `actions/checkout` v4.2.2 is `11bd71901bbe5b1630ceea73d27597364c9af683`. Look up the SHA for the version you use; don't copy this one without checking.
