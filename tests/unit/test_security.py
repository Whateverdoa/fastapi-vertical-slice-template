"""
Unit Tests for Security Utilities

Tests for password hashing and JWT token operations.
"""

import pytest
from datetime import timedelta

from src.shared.auth.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


@pytest.mark.unit
def test_password_hashing() -> None:
    """
    Test password hashing and verification
    """
    password = "test_password_123"
    hashed = hash_password(password)

    # Hash should be different from original
    assert hashed != password

    # Should verify correctly
    assert verify_password(password, hashed) is True

    # Should fail with wrong password
    assert verify_password("wrong_password", hashed) is False


@pytest.mark.unit
def test_password_hashing_different_hashes() -> None:
    """
    Test that same password produces different hashes (due to salt)
    """
    password = "test_password_123"
    hash1 = hash_password(password)
    hash2 = hash_password(password)

    # Hashes should be different
    assert hash1 != hash2

    # Both should verify correctly
    assert verify_password(password, hash1) is True
    assert verify_password(password, hash2) is True


@pytest.mark.unit
def test_create_access_token() -> None:
    """
    Test JWT token creation
    """
    data = {"sub": "user@example.com", "role": "user"}
    token = create_access_token(data)

    # Token should be a string
    assert isinstance(token, str)
    assert len(token) > 0


@pytest.mark.unit
def test_decode_access_token() -> None:
    """
    Test JWT token decoding
    """
    data = {"sub": "user@example.com", "role": "user"}
    token = create_access_token(data)

    # Decode token
    decoded = decode_access_token(token)

    # Should contain original data
    assert decoded is not None
    assert decoded["sub"] == "user@example.com"
    assert decoded["role"] == "user"
    assert "exp" in decoded  # Should have expiration


@pytest.mark.unit
def test_decode_invalid_token() -> None:
    """
    Test decoding an invalid token
    """
    invalid_token = "invalid.token.here"
    decoded = decode_access_token(invalid_token)

    # Should return None for invalid token
    assert decoded is None


@pytest.mark.unit
def test_token_expiration() -> None:
    """
    Test token creation with custom expiration
    """
    data = {"sub": "user@example.com"}
    expires_delta = timedelta(minutes=60)

    token = create_access_token(data, expires_delta=expires_delta)
    decoded = decode_access_token(token)

    assert decoded is not None
    assert "exp" in decoded
