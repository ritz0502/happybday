import pika


# Establish a connection to RabbitMQ
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()


# Declare an exchange (direct type)
channel.exchange_declare(exchange='direct_logs', exchange_type='direct')


# Declare a queue
queue_name = 'hello'
channel.queue_declare(queue=queue_name)


# Bind the queue to the exchange using a routing key ('info')
channel.queue_bind(exchange='direct_logs', queue=queue_name, routing_key='info')


# Send a message to the exchange with the routing key 'info'
message = 'Hello, RabbitMQ!'
channel.basic_publish(exchange='direct_logs', routing_key='info', body=message)
print(f" [x] Sent '{message}'")


# Close the connection
connection.close()
