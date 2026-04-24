import paho.mqtt.client as mqtt
import time
import random

BROKER = "broker"
TOPIC = "iot/temperature"

# ✅ إضافة callback_api_version لإزالة التحذير
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, 1883, 60)

print("✅ Sensor started, sending data...")

while True:
    temp = round(random.uniform(20.0, 40.0), 2)
    message = f"Temperature: {temp}°C"
    client.publish(TOPIC, message)
    print(f"📤 Sent: {message}", flush=True)
    time.sleep(3)