"""Tests for [[ project_name ]]."""

from [[ project_name ]] import hello


def test_hello_default() -> None:
    """Test hello function with default argument."""
    result = hello()
    assert result == "Hello, World!"


def test_hello_custom_name() -> None:
    """Test hello function with custom name."""
    result = hello("Alice")
    assert result == "Hello, Alice!"


def test_hello_empty_string() -> None:
    """Test hello function with empty string."""
    result = hello("")
    assert result == "Hello, !"
