"""
Deliberately vulnerable Flask app for demo purposes.

WARNING: This code is INTENTIONALLY INSECURE. It is designed to trigger
security scanner findings when used as a PR diff.
DO NOT deploy this code anywhere.
"""

from flask import Flask, request
import sqlite3
print("hello")
app = Flask(__name__)

# ── Vulnerability 1: eval() on user input ─────────────────────────────────────
# Semgrep rule: python.lang.security.audit.eval.eval-detected
# Expected severity: CRITICAL (escalated from ERROR)
@app.route("/calculate")
def calculate():
    expression = request.args.get("expr", "")
    # DANGEROUS: eval() executes arbitrary Python code from user input
    result = eval(expression)
    return str(result)


# ── Vulnerability 3: SQL injection via string formatting ──────────────────────
# Semgrep rule: python.flask.injection / python.lang.security.sqli
# Expected severity: CRITICAL (injection-class rule)
@app.route("/user")
def get_user():
    username = request.args.get("name", "")
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    # DANGEROUS: direct string interpolation into SQL query
    query = "SELECT * FROM users WHERE username = '%s'" % username
    cur.execute(query)
    rows = cur.fetchall()
    conn.close()
    return str(rows)


if __name__ == "__main__":
    app.run(debug=True)
