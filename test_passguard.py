
import pytest

from Passguard import (
    check_length,
    check_lowercase,
    check_uppercase,
    check_digits,
    check_symbols,
    calculate_entropy,
    check_common_password,
    check_keyboard_sequence,
    check_repeated_characters,
    check_year_pattern
)


def test_length():
    assert check_length("SecureDemo@2026")
    assert not check_length("abc123")


def test_lowercase():
    assert check_lowercase("hello")


def test_uppercase():
    assert check_uppercase("HELLO")


def test_digits():
    assert check_digits("hello123")


def test_symbols():
    assert check_symbols("hello@")


def test_entropy():
    assert calculate_entropy("SecureDemo@2026") > 0


def test_common_password():
    assert check_common_password("Password2024!")


def test_keyboard_sequence():
    assert check_keyboard_sequence("Myqwerty123!")


def test_repeated_characters():
    assert check_repeated_characters("Hellooo123!")


def test_year_pattern():
    assert check_year_pattern("Password2024!")


def test_no_year_pattern():
    assert not check_year_pattern("SecureDemo@ABCD")
