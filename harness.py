"""Harness entrypoint wrapper (submission layout compatibility).

The actual solve loop lives in serve.py / taskbridge.py.
"""
from serve import solve  # noqa: F401

__all__ = ["solve"]
