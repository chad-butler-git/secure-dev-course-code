# A03:2025 Software Supply Chain Failures

Code from the A03 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A03_2025-Software_Supply_Chain_Failures/

On screen in the video: JavaScript (npm) and GitHub Actions. The other languages carry the same fix.

| File | What it is |
|---|---|
| [`javascript/vulnerable/package.json`](javascript/vulnerable/package.json) | RISKY. Caret ranges accept any newer version |
| [`ci/fixed/build.yml`](ci/fixed/build.yml) | Install from the committed lockfile with npm ci |
| [`javascript/fixed/.npmrc`](javascript/fixed/.npmrc) | Install scripts off by default |
| [`find-it.sh`](find-it.sh) | Commands from "Find it in your code" |
| [`python/fixed/requirements.txt`](python/fixed/requirements.txt) | Fixed version. Python (pip). Pin with hashes so a new upload under the same version can't slip in |
| [`go/fixed/verify.sh`](go/fixed/verify.sh) | Fixed version. Go (modules). `go.sum` records a checksum for every module version, and the checksum database catches a version that changes after publication |
| [`java/fixed/pom-dependency-check.xml`](java/fixed/pom-dependency-check.xml) | Fixed version. Java (Maven). Fail the build on known-vulnerable components with OWASP Dependency-Check |
