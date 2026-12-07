
import pytest

from Src.data_validator import validate_sensor


# Test 1: Normal vehicle speed
def test_normal_vehicle_speed():
    result = validate_sensor("vehicle_speed", 80)
    assert result == "NORMAL"


# Test 2: Vehicle speed exceeds maximum limit
def test_high_vehicle_speed():
    result = validate_sensor("vehicle_speed", 190)
    assert result == "WARNING"


# Test 3: Normal engine temperature
def test_normal_engine_temperature():
    result = validate_sensor("engine_temperature", 85)
    assert result == "NORMAL"


# Test 4: Engine temperature exceeds maximum limit
def test_high_engine_temperature():
    result = validate_sensor("engine_temperature", 115)
    assert result == "WARNING"


# Test 5: Battery voltage below minimum limit
def test_low_battery_voltage():
    result = validate_sensor("battery_voltage", 10.5)
    assert result == "WARNING"


# Test 6: Battery voltage within acceptable limits
def test_normal_battery_voltage():
    result = validate_sensor("battery_voltage", 12.5)
    assert result == "NORMAL"


# Test 7: Boundary value testing
def test_engine_temperature_at_maximum_limit():
    result = validate_sensor("engine_temperature", 110)
    assert result == "NORMAL"


# Test 8: Unknown sensor
def test_unknown_sensor():
    with pytest.raises(ValueError):
        validate_sensor("unknown_sensor", 50)


# Test 9: Invalid sensor reading
def test_invalid_sensor_value():
    with pytest.raises(TypeError):
        validate_sensor("engine_temperature", "invalid")
