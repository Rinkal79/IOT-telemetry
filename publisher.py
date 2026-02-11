"""
IoT Temperature Simulator 
Author: Rinkal Patel
Description: This script acts as a virtual IoT device.
            It periodically publishes temperature telemetry data

Used for:
- Local IoT backend testing
- Backend / cloud development without hardware
"""
import json
import time
import random
import paho.mqtt.client as mqtt

#MQTT configuration
MQTT_BROKER_HOST = "localhost"   # MQTT broker address
MQTT_BROKER_PORT = 1883          # Default MQTT port (non-TLS)
MQTT_TOPIC = "sensor/temperature"
PUBLISH_INTERVAL_SECONDS = 5     # Send data every 5 seconds

# Initialize the MQTT Client
client = mqtt.Client()
# Establish connection to the MQTT broker
client.connect(MQTT_BROKER_HOST, MQTT_BROKER_PORT, keepalive=60)

#publish loop
while True:
    # Simulate a temperature sensor reading (20.0°C to 30.0°C)
    temperature = round(random.uniform(20, 30), 2)
    # Prepare telemetry payload in JSON format
    payload = json.dumps({"temperature": temperature})
    # Publish telemetry data to the MQTT topic
    client.publish("sensor/temperature", payload)
    print("Published telemetry:", payload)
    time.sleep(PUBLISH_INTERVAL_SECONDS)