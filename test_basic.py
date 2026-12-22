
# NYC Taxi Analytics Dashboard - Unit Tests

def test_dashboard_project_name():
    project_name = "NYC Taxi Analytics Dashboard"

    assert project_name == "NYC Taxi Analytics Dashboard"


def test_taxi_types():
    taxi_types = ["Green", "Yellow", "FHVHV"]

    assert len(taxi_types) == 3
    assert "Green" in taxi_types
    assert "Yellow" in taxi_types
    assert "FHVHV" in taxi_types


def test_revenue_calculation():
    fares = [100, 200, 300]

    total_revenue = sum(fares)

    assert total_revenue == 600


def test_trip_count():
    trip_counts = [1000, 2000, 3000]

    total_trips = sum(trip_counts)

    assert total_trips == 6000


def test_average_fare():
    fares = [100, 200, 300]

    average_fare = sum(fares) / len(fares)

    assert average_fare == 200


def test_no_negative_trip_counts():
    trip_counts = [100, 250, 500, 750]

    assert all(count >= 0 for count in trip_counts)
