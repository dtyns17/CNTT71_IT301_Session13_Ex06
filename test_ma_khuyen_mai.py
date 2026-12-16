import pytest

from ma_khuyen_mai import clean_codes, new_codes


def test_clean_codes_example_and_order():
    codes = [
        "XANH50",
        " xanhtet ",
        "GIAM20",
        "",
        "XANH50",
        "Giam20 ",
        "SANBAY",
        "   ",
    ]

    assert clean_codes(codes) == [
        "XANH50",
        "XANHTET",
        "GIAM20",
        "SANBAY",
    ]


def test_clean_codes_empty_and_whitespace():
    assert clean_codes([]) == []
    assert clean_codes(["", " ", "   ", "\t"]) == []


def test_clean_codes_case_insensitive_duplicates():
    assert clean_codes(["giam20", " GIAM20 ", "Giam20"]) == ["GIAM20"]


def test_new_codes_example():
    assert new_codes(
        ["GIAM20", "sanbay"],
        ["SANBAY", "DEMMUA", "giam20", "DEMMUA", "MUAXUAN"],
    ) == ["DEMMUA", "MUAXUAN"]


def test_new_codes_no_new_codes_and_large_batch():
    assert new_codes(
        ["XANH50", "GIAM20"],
        ["xanh50", "giam20"],
    ) == []

    existing = [f"M{i:06d}" for i in range(60000)]
    incoming = [f"M{i:06d}" for i in range(30000, 90000)]

    result = new_codes(existing, incoming)
    assert len(result) == 30000
    assert result[0] == "M030000"
    assert result[-1] == "M089999"
