from connection import channel, connection

import json

channel.queue_declare(

    queue = "email_queue",

    durable = True,

    arguments = {
        "x-queue-type":"quorum",
    }
)

channel.basic_publish(

    exchange = "", #Default exchange

    routing_key = "email_queue",

    body = json.dumps(
        obj = {
            "to":"example@gmail.com",
            "message":"Order Created",
        }
    )
)

connection.close()