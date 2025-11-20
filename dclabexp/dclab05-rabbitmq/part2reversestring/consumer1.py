#consumer1.py:
import pika


# Setup connection
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()


# Declare exchange and queue
channel.exchange_declare(exchange='text_processing', exchange_type='direct', durable=True)
queue_name = 'string_queue'
channel.queue_declare(queue=queue_name, durable=True)
channel.queue_bind(exchange='text_processing', queue=queue_name, routing_key='string')


# Callback function
def callback(ch, method, properties, body):
    message = body.decode()
    reversed_string = message[::-1]
    word_count = len(message.split())
    print(f" [x] Received: {message}")
    print(f"     → Reversed: {reversed_string}")
    print(f"     → Word Count: {word_count}")


# Start consuming
channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)
print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()