from connection import channel

# Deleting a queue

channel.queue_delete(

    queue = "logs",
)

# Creating a queue

log_queue = channel.queue_declare(

    queue = "log_queue",

    durable = True,

    arguments = {

        "x-queue-type":"quorum",

    }

)


# Queue Binding
channel.queue_bind(

    queue = log_queue.method.queue,

    exchange = "logs",
)

channel.queue_bind(

    queue = "order_queue",

    exchange = "logs"
)


# Queue Unbinding

channel.queue_unbind(

    queue = "log_queue",

    exchange = "logs"
)

channel.queue_unbind(

    queue = "order_queue",

    exchange = "logs",
)