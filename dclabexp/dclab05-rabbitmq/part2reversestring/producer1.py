import pika
import time
import random


sentences = [
    "The quick brown fox",
    "Jumps over the lazy dog",
    "Python and RabbitMQ are fun",
    "Hello from the producer",
    "Concurrency is powerful"
]


# Setup connection
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()


# Declare exchange and queue
channel.exchange_declare(exchange='text_processing', exchange_type='direct', durable=True)
queue_name = 'string_queue'
channel.queue_declare(queue=queue_name, durable=True)
channel.queue_bind(exchange='text_processing', queue=queue_name, routing_key='string')


try:
    while True:
        message = random.choice(sentences)
        channel.basic_publish(
            exchange='text_processing',
            routing_key='string',
            body=message
        )
        print(f" [x] Sent: {message}")
        time.sleep(2)
except KeyboardInterrupt:
    print("Producer stopped.")
    connection.close()