
import pandas as pd


def read_sensor_data(file_path):
    """
    Reads vehicle sensor data and returns it as dataframe.
    """

    try:
        sensor_data = pd.read_csv(file_path)

        # Check for missing values
        if sensor_data.isnull().values.any():
            raise ValueError("Sensor data contains missing values")

        # Convert sensor readings to numeric values
        sensor_columns = [
            "vehicle_speed",
            "engine_temperature",
            "battery_voltage"
        ]

        for column in sensor_columns:
            sensor_data[column] = pd.to_numeric(
                sensor_data[column], errors="raise"
            )

        return sensor_data

    except FileNotFoundError:
        print(f"Error: File not found - {file_path}")

    except (ValueError, KeyError) as error:
        print(f"Error processing sensor data: {error}")

    return None
