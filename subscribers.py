from connection import channel

import sys, os

def main():

    def on_message_callback(channel, method, properties, body):
        
        print("This is a global callback method")

    channel.basic_consume(

        queue = "email_queue",

        on_message_callback = on_message_callback,


    )

    channel.basic_consume(

        queue = "queue_one",

        on_message_callback = on_message_callback,
    )


    channel.basic_consume(

        queue = "order_queue",

        on_message_callback = on_message_callback
    )

    print("Looking For Messages")

    channel.start_consuming()


if __name__ == "__main__":
    try:

        main()

    except KeyboardInterrupt:

        print("Keyboard Interrupt")

    try:

        sys.exit(0)

    except SystemExit:

        os._exit(0)