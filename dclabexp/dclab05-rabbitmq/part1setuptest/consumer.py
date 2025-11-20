import pika


# Establish a connection to RabbitMQ
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()


# Declare an exchange (direct type)
channel.exchange_declare(exchange='direct_logs', exchange_type='direct')


# Declare the queue
queue_name = 'hello'
channel.queue_declare(queue=queue_name)


# Bind the queue to the exchange using the routing key ('info')
channel.queue_bind(exchange='direct_logs', queue=queue_name, routing_key='info')


# Define a callback function to handle the message
def callback(ch, method, properties, body):
    print(f" [x] Received {body.decode()}")  # Decode byte message


# Start consuming messages from the queue
channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)


print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()
