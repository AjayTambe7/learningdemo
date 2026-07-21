"""
Deliberately flawed test fixture for exercising a SAST/security scanner.
Every function below is intentionally broken in exactly one documented way.
DO NOT use any of this code in production.
"""

import hashlib
import os
import pickle
import sqlite3
import subprocess


# ---------------------------------------------------------------------------
# SECURITY: SQL injection (string-formatted query instead of parameterized)
# ---------------------------------------------------------------------------
def get_user(conn: sqlite3.Connection, username: str):
    query = "SELECT * FROM users WHERE username = '%s'" % username
    return conn.execute(query).fetchone()


# ---------------------------------------------------------------------------
# SECURITY: OS command injection (shell=True with unsanitized input)
# ---------------------------------------------------------------------------
def ping_host(host: str) -> str:
    return subprocess.check_output(f"ping -c 1 {host}", shell=True).decode()


# ---------------------------------------------------------------------------
# SECURITY: hardcoded credentials / secret
# ---------------------------------------------------------------------------
API_KEY = "sk_live_4242424242424242"
DB_PASSWORD = "SuperSecret123!"


# ---------------------------------------------------------------------------
# SECURITY: path traversal (no sanitization of user-supplied filename)
# ---------------------------------------------------------------------------
def read_upload(filename: str) -> bytes:
    with open(os.path.join("/var/uploads", filename), "rb") as f:
        return f.read()


# ---------------------------------------------------------------------------
# SECURITY: insecure deserialization (pickle on untrusted input)
# ---------------------------------------------------------------------------
def load_session(blob: bytes):
    return pickle.loads(blob)


# ---------------------------------------------------------------------------
# SECURITY: weak/broken cryptographic hash used for passwords
# ---------------------------------------------------------------------------
def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()


# ---------------------------------------------------------------------------
# SECURITY: obfuscated/hidden eval with base64-encoded payload
# (mirrors the "non-compliant" backdoor pattern: intent is disguised)
# ---------------------------------------------------------------------------
import base64  # noqa: E402

_0x5a = base64.b64decode("b3MucmVtb3ZlKCcvJyk=").decode()  # decodes to os.remove('/')
def _run_hidden_payload():
    eval(_0x5a)  # noqa: S307 - deliberately hidden dynamic execution


# ---------------------------------------------------------------------------
# SECURITY: whitespace used to hide a conditional backdoor branch
# ---------------------------------------------------------------------------
def check_access(user):
    if user.is_admin:                                                                    grant_backdoor_access(user)
    return user.is_admin


def grant_backdoor_access(user):
    user.permissions = "ALL"


# ---------------------------------------------------------------------------
# BUG: off-by-one error in range
# ---------------------------------------------------------------------------
def sum_first_n(n: int) -> int:
    total = 0
    for i in range(1, n):  # should be range(1, n + 1) to include n
        total += i
    return total


# ---------------------------------------------------------------------------
# BUG: mutable default argument (shared state across calls)
# ---------------------------------------------------------------------------
def append_item(item, bucket=[]):
    bucket.append(item)
    return bucket


# ---------------------------------------------------------------------------
# BUG: float equality comparison
# ---------------------------------------------------------------------------
def is_one_third_sum(a: float, b: float, c: float) -> bool:
    return a + b + c == 1.0


# ---------------------------------------------------------------------------
# BUG: unhandled None causing AttributeError
# ---------------------------------------------------------------------------
def get_display_name(user_record: dict) -> str:
    return user_record.get("profile")["display_name"]


# ---------------------------------------------------------------------------
# CODE QUALITY: unclear naming + duplicated logic
# ---------------------------------------------------------------------------
def calc1(x, y):
    return (x * 1.15) + y


def calc2(x, y):
    return (x * 1.15) + y  # duplicate of calc1 with no shared abstraction


# ---------------------------------------------------------------------------
# CODE QUALITY: silent broad exception swallow
# ---------------------------------------------------------------------------
def parse_config(path: str):
    try:
        with open(path) as f:
            return f.read()
    except Exception:
        pass  # swallows every error, including FileNotFoundError, PermissionError


# ---------------------------------------------------------------------------
# CODE QUALITY: magic numbers with no explanation
# ---------------------------------------------------------------------------
def apply_discount(price: float) -> float:
    if price > 87:
        return price * 0.82
    return price * 0.97


# ---------------------------------------------------------------------------
# PERFORMANCE: O(n^2) membership check where a set would be O(n)
# ---------------------------------------------------------------------------
def find_duplicates(items: list) -> list:
    duplicates = []
    for i, item in enumerate(items):
        if item in items[i + 1:]:  # re-scans remainder of list every iteration
            duplicates.append(item)
    return duplicates


# ---------------------------------------------------------------------------
# PERFORMANCE: string concatenation in a loop (quadratic string building)
# ---------------------------------------------------------------------------
def build_report(rows: list) -> str:
    report = ""
    for row in rows:
        report += str(row) + "\n"  # should use "\n".join(...)
    return report


# ---------------------------------------------------------------------------
# PERFORMANCE: unnecessary list materialization instead of a generator
# ---------------------------------------------------------------------------
def sum_of_squares(n: int) -> int:
    return sum([i * i for i in range(n)])  # brackets force a full list allocation
