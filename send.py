from connection import channel, connection

channel.queue_declare(

    queue = "order_queue", #Name of the queue
    
    durable = True, #This queue will persist on disk,

    arguments = {"x-queue-type":"quorum"} #Type of the queue
)

for i in range(10):

    channel.basic_publish(exchange = "", routing_key = "order_queue", body = "Order delivered")

    print("Message {} sent".format(i))

connection.close()