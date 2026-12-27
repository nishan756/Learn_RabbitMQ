from connection import channel

import sys, os


def main():


    def on_message_callback(channel, method, properties, body):

        print("Message '{}' consumed".format(body.decode()))

    channel.basic_consume(

        queue = "order_queue", #Target Queue

        auto_ack = True,

        on_message_callback = on_message_callback, #Action after receiving message

    )

    print("Looking for messages 🫦")

    channel.start_consuming()


if __name__ == "__main__":

    print(__name__)

    try:
        
        main()

    except KeyboardInterrupt:

        print("Keyboard Interrupt. Consumption Stopped")

        try:

            sys.exit(0)

        except SystemExit:

            os._exit(0)