
from sensor_reader import read_sensor_data
from data_validator import validate_sensor


def main():

    file_path = "data/sensor_data.csv"

    # Read sensor data using Pandas
    sensor_data = read_sensor_data(file_path)

    if sensor_data is None:
        print("Unable to process sensor data.")
        return

    print("\n======= VEHICLE SENSOR MONITORING SYSTEM=======")
    
    
    for _, reading in sensor_data.iterrows():

        print(f"\nTimestamp: {reading['timestamp']}")
        print("------------------------------------------")

        sensors = {
            "vehicle_speed": ("Vehicle Speed", "km/h"),
            "engine_temperature": ("Engine Temperature", "°C"),
            "battery_voltage": ("Battery Voltage", "V")
        }

        for sensor_name, (display_name, unit) in sensors.items():

            value = reading[sensor_name]

            status = validate_sensor(sensor_name, value)

            print(f"{display_name}: {value} {unit}")
            print(f"Status: {status}")

        print("------------------------------------------")


if __name__ == "__main__":
    main()
