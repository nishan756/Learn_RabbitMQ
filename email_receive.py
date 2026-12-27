from connection import channel

import sys, os, json

def main():

    def on_message_callback(channel, method, properties, body):

        data = json.loads(body)

        print("Email sent to {}".format(data["to"]))

    channel.basic_consume(

        queue = "email_queue",

        on_message_callback = on_message_callback,

        auto_ack = True
    )

    print("Looking for messages.....")

    channel.start_consuming()


if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("Keyboard Interrupt. Consumption Stopped")

    try:

        sys.exit(0)

    except SystemExit:

        os._exit(0)