# Python Fraud Detection Service — Sample Vulnerable Project

This is a deliberately vulnerable sample project for testing PR Security Guard
against Python code and PyPI dependencies.

## Setup

1. Create a new GitHub repo, e.g. `python-fraud-detection-test`
2. Push this folder's contents as the initial commit on `main`
3. Register the PR Security Guard webhook on this repo (Settings → Webhooks)
4. Create a new branch, modify `app.py` or `requirements.txt`, open a PR

## What should get flagged

**From `requirements.txt` (PyPI/OSV CVE scan):**
- `flask==1.1.2` — multiple known CVEs in old Flask versions
- `pyyaml==5.3.1` — CVE-2020-14343 (arbitrary code execution via full_load)
- `jinja2==2.11.2` — CVE-2020-28493 (ReDoS)
- `cryptography==3.2` — multiple CVEs in old cryptography versions
- `pyjwt==1.7.1` — CVE-2022-29217 (algorithm confusion)

**From `app.py` (Mistral Codestral semantic analysis + regex prefilter):**
- Hardcoded API key, secret key, DB password (CRITICAL)
- PostgreSQL connection string with embedded credentials (CRITICAL)
- SQL injection via `%` string formatting (HIGH)
- Command injection via `subprocess.run(shell=True)` (HIGH)
- Insecure deserialization via `pickle.loads()` on untrusted data (HIGH)
- `eval()` on user-supplied input — remote code execution (HIGH)
- Card number and CVV printed to logs (MEDIUM — PCI violation)
- Unsafe `yaml.load()` instead of `yaml.safe_load()` (MEDIUM)
- CORS wildcard origin (MEDIUM)

## Expected result

PR should be **BLOCKED** with multiple CRITICAL and HIGH findings posted as
PR comments, plus a summary table. This validates the agent works correctly
on Python code and PyPI dependency scanning, not just Java/Maven.
