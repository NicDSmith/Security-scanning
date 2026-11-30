"""Synthetic CodeQL demo: intentionally hash fake password data with MD5."""

import hashlib

DEMO_ONLY_PASSWORD = "synthetic-password-not-a-credential"


def demo_password_digest(password: str) -> str:
    """Return an intentionally weak digest of synthetic demo input."""
    return hashlib.md5(password.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    print(demo_password_digest(DEMO_ONLY_PASSWORD))
