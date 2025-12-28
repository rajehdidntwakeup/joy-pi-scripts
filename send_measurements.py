#!/#!/usr/bin/python

import RPi.GPIO as GPIO
import dht11
import requests

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
GPIO.cleanup()

instance = dht11.DHT11(pin=4)

base_url = "http://192.168.1.183:8080"
auth_url = base_url + "/auth/authenticate"
measurements_url = base_url + "/measurements"

sensor_id = 1
username = "sensor"
password = username

def fetch_token():
    request = {"username": username,
        "password": password}
    response = requests.post(auth_url, json=request)
    return response

def send_measurement(body, token):
    request_headers = {"Authorization": "Bearer {token}", "Content-Type": "application/json"}
    response = requests.post(measurements_url, headers=request_headers, json=body)
    return response

response = fetch_token()
token = response.json().get("token")

while True:
    result = instance.read()
    if result.is_valid():
        measurement = {
            "sensorId": sensor_id,
            "temperature": result.temperature,
            "humidity": result.humidity
        }
        response = send_measurement(measurement, token)