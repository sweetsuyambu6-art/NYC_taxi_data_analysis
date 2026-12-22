mkdir -p tests
git rm -f Test_Basic.py 2>/dev/null || true

cat <<'EOF' > tests/test_basic.py
import math
import pytest


def calculate_total_revenue(fares: list[float]) -> float:
    return sum(fares)


def calculate_average_fare(fares: list[float]) -> float:
    if not fares:
        raise ValueError("fares must not be empty")
    return sum(fares) / len(fares)


def validate_trip_counts(trip_counts: list[int]) -> bool:
    return all(count >= 0 for count in trip_counts)


def test_project_name():
    project_name = "NYC Taxi Analytics Dashboard"
    assert project_name == "NYC Taxi Analytics Dashboard"


def test_taxi_types():
    taxi_types = ["Green", "Yellow", "FHVHV"]

    assert len(taxi_types) == 3
    assert "Green" in taxi_types
    assert "Yellow" in taxi_types
    assert "FHVHV" in taxi_types


@pytest.mark.parametrize(
    ("fares", "expected"),
    [
        ([100, 200, 300], 600),
        ([0, 0, 0], 0),
        ([12.5, 7.5], 20.0),
        ([], 0),
    ],
)
def test_revenue_calculation(fares, expected):
    assert math.isclose(calculate_total_revenue(fares), expected)


def test_trip_count():
    trip_counts = [1000, 2000, 3000]
    assert sum(trip_counts) == 6000


def test_average_fare():
    fares = [100, 200, 300]
    assert calculate_average_fare(fares) == 200


def test_average_fare_empty_raises():
    with pytest.raises(ValueError, match="fares must not be empty"):
        calculate_average_fare([])


@pytest.mark.parametrize(
    ("trip_counts", "expected"),
    [
        ([100, 250, 500, 750], True),
        ([0, 10, 20], True),
        ([100, -1, 200], False),
    ],
)
def test_no_negative_trip_counts(trip_counts, expected):
    assert validate_trip_counts(trip_counts) is expected
EOF
