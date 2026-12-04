"""
Deliberately insecure config — demo only.

WARNING: The credentials below are FAKE/EXAMPLE values from AWS documentation
and are NOT real secrets. They are included here to trigger gitleaks detection.
See: https://docs.aws.amazon.com/general/latest/gr/aws-sec-cred-types.html

DO NOT use these values in any real system. DO NOT commit real credentials.
"""

# ── Vulnerability 2: Hardcoded fake AWS credentials ───────────────────────────
# These are the AWS-documented example credentials (NOT real / NOT valid).
# Gitleaks rule: aws-access-token / aws-secret-access-key
# Expected severity: CRITICAL
#
# FAKE KEY — for scanner demo only
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
# FAKE SECRET — for scanner demo only
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

DATABASE_URL = "sqlite:///app.db"
SECRET_KEY = "dev-only-not-for-production"
DEBUG = True
