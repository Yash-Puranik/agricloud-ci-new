
from meteo_client import get_live_weather


def test_satellite_weather_structure():
    data = get_live_weather()

    assert "temperature" in data
    assert "humidity" in data
    assert isinstance(data["temperature"], (int, float))
    assert isinstance(data["humidity"], (int, float))
