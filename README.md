# Secure Development Course: Code Examples

The code from Mission InfoSec's secure development course, one folder per category of the [OWASP Top 10:2025](https://top10.owasp.org/2025/). Each module shows its code on screen in one language. This repository has that code, plus the same fix in Python, Java, Go, and JavaScript.

## Read This First

- **These are snippets, not applications.** Each file shows one pattern from the video, at the size it fits on screen. They leave out imports, setup, and error handling that isn't the point of the lesson. Don't expect them to compile or run as-is.
- **Files under `vulnerable/` are vulnerable on purpose.** They're the "before" picture from each module. Don't copy them into real code.
- **`find-it.sh` files are commands to run against your own code.** Run them only against code and systems you're allowed to test, and send repeated requests only to a test environment.

## Layout

```
aNN-category-name/
  README.md          what each file shows
  <language>/
    vulnerable/      the code the module breaks
    fixed/           the code the module fixes it with
  find-it.sh         the "Find it in your code" commands, where the module has them
```

The language shown on screen has both `vulnerable/` and `fixed/`. The other languages have the fix only. `web/` holds HTML, and `ci/` holds GitHub Actions workflows.

| Module | On screen |
|---|---|
| [A01 Broken Access Control](a01-broken-access-control/) | Python (FastAPI) |
| [A02 Security Misconfiguration](a02-security-misconfiguration/) | Java (Spring Boot) |
| [A03 Software Supply Chain Failures](a03-software-supply-chain-failures/) | JavaScript (npm), GitHub Actions |
| [A04 Cryptographic Failures](a04-cryptographic-failures/) | Go |
| [A05 Injection](a05-injection/) | Java (JDBC) |
| [A06 Insecure Design](a06-insecure-design/) | Python (FastAPI) |
| [A07 Authentication Failures](a07-authentication-failures/) | JavaScript (Express) |
| [A08 Software or Data Integrity Failures](a08-software-or-data-integrity-failures/) | HTML, GitHub Actions |
| [A09 Security Logging and Alerting Failures](a09-security-logging-and-alerting-failures/) | Go |
| [A10 Mishandling of Exceptional Conditions](a10-mishandling-of-exceptional-conditions/) | Python |

## AI Coding Agents

[`AGENTS.md`](AGENTS.md) collects the security rule from the end of every module in one file. Copy the rules that fit your code into your own repository.

## Questions

Email info@missioninfosec.com.
