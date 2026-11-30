"""Synthetic CodeQL demo: intentionally use a weak hash on non-sensitive text."""

import hashlib


def demo_digest() -> str:
    """Return a repeatable digest for this demo only."""
    return hashlib.md5(b"GHAS demo only").hexdigest()


if __name__ == "__main__":
    print(demo_digest())
