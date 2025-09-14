from kafka import KafkaProducer
import pandas as pd
import json
import time

df = pd.read_csv("creditcard.csv")
producer = KafkaProducer(
    bootstrap_servers='kafka:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

while True:
    sample = df.sample(1).to_dict(orient='records')[0]
    producer.send('transactions', sample)
    print("Transaction envoyée:", sample)
    time.sleep(1)
