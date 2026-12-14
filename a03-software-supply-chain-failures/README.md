# A03:2025 Software Supply Chain Failures

Code from the A03 module of the Mission InfoSec secure development course. OWASP's page for this category: https://top10.owasp.org/2025/A03_2025-Software_Supply_Chain_Failures/

On screen in the video: JavaScript (npm) and GitHub Actions. The other languages carry the same fix.

| File | What it is |
|---|---|
| [`javascript/vulnerable/package.json`](javascript/vulnerable/package.json) | RISKY. Caret ranges accept any newer version |
| [`ci/fixed/build.yml`](ci/fixed/build.yml) | Install from the committed lockfile with npm ci |
| [`ci/fixed/dependabot.yml`](ci/fixed/dependabot.yml) | Rule 3, all languages: a five-day cooldown before Dependabot proposes a new release |
| [`javascript/fixed/.npmrc`](javascript/fixed/.npmrc) | Install scripts off by default |
| [`find-it.sh`](find-it.sh) | Commands from "Find it in your code" |
| [`python/fixed/requirements.txt`](python/fixed/requirements.txt) | Fixed version. Python (pip). Rule 1: pin with hashes so a new upload under the same version can't slip in |
| [`python/fixed/pip.conf`](python/fixed/pip.conf) | Fixed version. Python (pip). Rule 2: wheels only, so installing never runs a package's build code |
| [`python/fixed/install.sh`](python/fixed/install.sh) | Fixed version. Python (pip and uv). Rules 1 and 2 in one install command |
| [`python/fixed/own-dependencies.sh`](python/fixed/own-dependencies.sh) | Fixed version. Python (pip). Rule 3: install from your own copy, not the public index |
| [`go/fixed/verify.sh`](go/fixed/verify.sh) | Fixed version. Go (modules). Rule 1: `go.sum` records a checksum for every module version, and the checksum database catches a version that changes after publication |
| [`go/fixed/install-scripts.sh`](go/fixed/install-scripts.sh) | Fixed version. Go (modules). Rule 2: nothing to turn off, with the one catch |
| [`go/fixed/own-dependencies.sh`](go/fixed/own-dependencies.sh) | Fixed version. Go (modules). Rule 3: vendor dependencies into the repo, or use an internal proxy |
| [`java/fixed/pom-dependency-check.xml`](java/fixed/pom-dependency-check.xml) | Fixed version. Java (Maven). Fail the build on known-vulnerable components with OWASP Dependency-Check |
