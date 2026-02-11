"""
main.py

Application entry point.
Starts the MQTT ingestion service.
"""

from app.mqtt_client import start_mqtt_client

def main():
    print("Starting IoT Telemetry Backend Service...")
    start_mqtt_client()


if __name__ == "__main__":
    main()
