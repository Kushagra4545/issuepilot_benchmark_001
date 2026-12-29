from date_utils import convert_to_utc


def test_utc_input():

    assert convert_to_utc(
        "2025-01-01T10:00:00+00:00"
    ) == "2025-01-01T10:00:00+00:00"


def test_positive_offset():

    assert convert_to_utc(
        "2025-01-01T10:00:00+05:30"
    ) == "2025-01-01T04:30:00+00:00"


def test_negative_offset():

    assert convert_to_utc(
        "2025-01-01T10:00:00-05:00"
    ) == "2025-01-01T15:00:00+00:00"