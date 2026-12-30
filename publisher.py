from connection import connection, channel

channel.basic_publish(

    exchange = "fanout",

    routing_key = "",

    body = "This is a message routed via Fanout Exchange",
)

connection.close()