import paho.mqtt.client as mqtt

BROKER = "broker"
TOPIC = "iot/temperature"

def on_connect(client, userdata, flags, reason_code, properties):
    print("✅ Server connected to broker!", flush=True)
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    print(f"📥 Received: {msg.payload.decode()}", flush=True)

# ✅ إضافة callback_api_version
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, 1883, 60)
print("🖥️ Server waiting for messages...", flush=True)
client.loop_forever()