
# Defining sensor operating limits.
SENSOR_LIMITS = {
    "vehicle_speed": (0, 180),
    "engine_temperature": (60, 110),
    "battery_voltage": (11, 14.5)
}


def validate_sensor(sensor_name, value):
    """
    Validates sensor data against presdetermined values.

    Returns NORMAL if within limits.
    Returns WARNING if outside limits.
    """

    if sensor_name not in SENSOR_LIMITS:
        raise ValueError(f"Unknown sensor: {sensor_name}")

    if not isinstance(value, (int, float)):
        raise TypeError("Sensor reading must be numeric")

    minimum, maximum = SENSOR_LIMITS[sensor_name]

    if minimum <= value <= maximum:
        return "NORMAL"

    return "WARNING"
