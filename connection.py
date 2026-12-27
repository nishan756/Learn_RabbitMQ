import os, pika as mq

from dotenv import load_dotenv

load_dotenv()

USERNAME = os.getenv("MQ_USERNAME")

PASSWORD = os.getenv("MQ_PASSWORD")

# Auth for MQ
credentials = mq.PlainCredentials(username = USERNAME, password = PASSWORD)

parameters = mq.ConnectionParameters(

    host = "localhost", #Name of the host or server

    credentials = credentials,
)

# Create a connection
connection = mq.BlockingConnection(parameters = parameters)

channel = connection.channel()