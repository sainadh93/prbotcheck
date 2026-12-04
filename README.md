# Vulnerable Demo Repository

This directory contains a **deliberately insecure** Python application designed
to trigger the security scanner findings in the AI PR Review Bot demo.

> ⚠️ **WARNING:** This code is intentionally broken from a security perspective.
> Do NOT deploy it anywhere. Do NOT use the credentials in any real context.

---

## What the bot should flag

| File | Line | Issue | Expected Severity | Scanner |
|------|------|-------|-------------------|---------|
| `app.py` | ~16 | `eval(user_input)` — arbitrary code execution | CRITICAL | Semgrep |
| `config.py` | ~21 | Fake AWS access key (`AKIAIOSFODNN7EXAMPLE`) | CRITICAL | Gitleaks |
| `config.py` | ~23 | Fake AWS secret key | CRITICAL | Gitleaks |
| `app.py` | ~30 | SQL injection via `%` string format | CRITICAL | Semgrep |
| `db.py` | ~12 | SQL injection via string concatenation | CRITICAL | Semgrep |
| `db.py` | ~19 | `exec(cmd)` — arbitrary code execution | CRITICAL | Semgrep |

The fake AWS credentials use the values from the
[official AWS documentation examples](https://docs.aws.amazon.com/general/latest/gr/aws-sec-cred-types.html)
and are not valid for any AWS account.

---

## How to run the demo locally

### 1. Pre-verify scanners produce findings

**Semgrep** (from the `vulnerable-demo-repo/` directory):
```bash
semgrep --config p/python --config p/secrets .
```
Expected: findings for `eval`, `exec`, SQL injection patterns.

**Gitleaks** (from the `vulnerable-demo-repo/` directory):
```bash
gitleaks detect --no-git --source . --report-format json
```
Expected: findings for the fake AWS credentials in `config.py`.

> **Note:** Gitleaks may or may not flag `SECRET_KEY = "dev-only-not-for-production"`
> depending on the version and ruleset. The AWS key pattern is well-established and
> should reliably trigger. If a finding doesn't appear, check your gitleaks version
> with `gitleaks version`.

---

### 2. Set up the GitHub repository

1. Create a new **public or private** GitHub repository.
2. Push the contents of `vulnerable-demo-repo/` to the `main` branch:
   ```bash
   cd vulnerable-demo-repo
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_ORG/YOUR_REPO.git
   git push -u origin main
   ```

3. Create a feature branch with a small change to one of the vulnerable files:
   ```bash
   git checkout -b add-vulnerability
   echo "# minor change" >> app.py
   git add app.py
   git commit -m "Add minor change"
   git push -u origin add-vulnerability
   ```

4. Open a PR from `add-vulnerability` → `main` on GitHub.

The bot will receive the webhook, scan the changed files, and post a review
with inline comments on the dangerous lines.

---

### 3. Expected bot output

The PR review should contain:

- A score well below 100 (likely 0 due to multiple CRITICAL findings)
- Status: **❌ FAIL**
- Inline comments on `eval()`, SQL injection lines
- A summary listing all findings with severity, file, line, rule, and message
- Scanner status showing semgrep ✅ and gitleaks ✅

---

## Known scanner behaviour notes

- **Semgrep `p/python`** reliably catches `eval()`, `exec()`, and string-formatted SQL.
- **Semgrep `p/secrets`** may catch the AWS key but gitleaks is more reliable for secrets.
- **Gitleaks** reliably flags `AKIAIOSFODNN7EXAMPLE` as an AWS access key pattern.
- The `SECRET_KEY` value (`"dev-only-not-for-production"`) may or may not trigger
  gitleaks depending on entropy thresholds in the installed version.
- Bandit (if enabled) will also catch `eval`, `exec`, and SQL injection.
