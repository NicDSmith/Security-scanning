"""Synthetic CodeQL demo: intentionally use weak hashes on non-sensitive text."""

import hashlib


def demo_digest() -> str:
    """Return a repeatable digest for this demo only."""
    return hashlib.md5(b"GHAS demo only").hexdigest()


def demo_legacy_digest() -> str:
    """Return a second repeatable digest to demonstrate weak-algorithm alerts."""
    return hashlib.sha1(b"GHAS demo only").hexdigest()


if __name__ == "__main__":
    print(demo_digest())
    print(demo_legacy_digest())
