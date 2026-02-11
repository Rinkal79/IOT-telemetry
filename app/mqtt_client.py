"""
mqtt_client.py

Handles MQTT connection and message ingestion.
Acts as the entry point for all IoT device telemetry.
"""

import paho.mqtt.client as mqtt


BROKER = "localhost"
PORT = 1883
TOPIC = "sensor/temperature"


def on_connect(client, userdata, flags, rc):
    """
    Callback executed when the client connects to the MQTT broker.
    """
    if rc == 0:
        print("MQTT connected successfully")
        client.subscribe(TOPIC)
    else:
        print(f"MQTT connection failed with code {rc}")


def on_message(client, userdata, msg):
    """
    Callback executed when a message is received from subscribed topic.
    """
    payload = msg.payload.decode()
    print(f"Telemetry received from {msg.topic}: {payload}")


def start_mqtt_client():
    """
    Initializes and starts the MQTT client loop.
    """
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(BROKER, PORT)
    client.loop_forever()
