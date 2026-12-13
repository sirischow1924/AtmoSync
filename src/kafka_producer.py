
import json
import random
import time
from datetime import datetime, timezone

from kafka import KafkaProducer

KAFKA_SERVER = "kafka:29092"
TOPIC = "sensor-data"

containers = ["CONT001", "CONT002", "CONT003"]

def create_producer():
    return KafkaProducer(
        bootstrap_servers=KAFKA_SERVER,
        value_serializer=lambda value: json.dumps(value).encode("utf-8"),
        retries=5
    )

def generate_sensor_reading(container_id):
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "container_id": container_id,
        "product": "Avocado",
        "temperature_c": round(random.uniform(4, 15), 2),
        "humidity_pct": round(random.uniform(60, 95), 2),
        "vibration_g": round(random.uniform(0.1, 2.0), 2)
    }

def main():
    producer = create_producer()
    print("AtmoSync Kafka Producer started...")
    print(f"Sending sensor data to {TOPIC} at {KAFKA_SERVER}")

    try:
        while True:
            for container_id in containers:
                reading = generate_sensor_reading(container_id)
                future = producer.send(TOPIC, value=reading)
                metadata = future.get(timeout=10)

                print(
                    f"Sent: {reading} | "
                    f"Partition: {metadata.partition} | "
                    f"Offset: {metadata.offset}"
                )

            producer.flush()
            time.sleep(2)

    except KeyboardInterrupt:
        print("\nStopping Kafka Producer...")

    finally:
        producer.close()
        print("Kafka Producer stopped.")

if __name__ == "__main__":
    main()
