# IoT Telemetry Backend
A FastAPI-based backend service that ingests IoT telemetry data via MQTT and exposes REST APIs for retrieval.

## Features
- MQTT client for real-time IoT data ingestion
- FastAPI REST API endpoints
- Simulated IoT device publisher

## Tech Stack
- Python
- FastAPI
- MQTT (paho-mqtt)
- Pytest
- Uvicorn

## Installation

1. Clone the repository
   git clone https://github.com/Rinkal79//iot-telemetry-backend.git

2. Create virtual environment
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate

3. Install dependencies
   pip install -r requirements.txt
    *Active virtual env source venv/bin/activate

## Run Application
    python3 -m app.main

## Run MQTT Publisher (Simulated Device)
    python publisher.py

## Swagger UI available at:
    http://127.0.0.1:8000/docs
